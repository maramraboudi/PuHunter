
import re
from datetime import datetime
from pathlib import Path


SYSLOG_PATTERN = re.compile(
    r"^(?P<month>[A-Z][a-z]{2})\s+"
    r"(?P<day>\d{1,2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<hostname>\S+)\s+"
    r"(?P<process>\S+?)(?:\[\d+\])?:\s+"
    r"(?P<message>.*)$"
)


# Failed password attempts, including invalid usernames
FAILED_PASSWORD = re.compile(
    r"Failed password for "
    r"(?:(?P<invalid_user>invalid user)\s+)?"
    r"(?P<username>\S+) from "
    r"(?P<ip>\S+) port (?P<port>\d+)"
)


# Successful SSH authentication
ACCEPTED_PASSWORD = re.compile(
    r"Accepted (?:password|publickey) for "
    r"(?P<username>\S+) from "
    r"(?P<ip>\S+) port (?P<port>\d+)"
)


# Explicit invalid user messages
INVALID_USER = re.compile(
    r"Invalid user (?P<username>\S+) from "
    r"(?P<ip>\S+)"
)


def read_authlog(file_path, year=None):
    """
    Parse Linux authentication logs.

    Detects:
        - Authentication failures
        - Invalid username attempts
        - Successful authentication

    Returns a list of structured events.
    """

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Authentication log not found: {file_path}"
        )

    if year is None:
        year = datetime.now().year

    events = []

    with file_path.open(
        "r",
        encoding="utf-8",
        errors="replace"
    ) as log:

        for line_number, line in enumerate(log, start=1):

            line = line.strip()

            if not line:
                continue

            header = SYSLOG_PATTERN.match(line)

            if not header:
                continue

            fields = header.groupdict()
            message = fields["message"]

            timestamp_text = (
                f'{year} {fields["month"]} '
                f'{fields["day"]} {fields["time"]}'
            )

            try:
                timestamp = datetime.strptime(
                    timestamp_text,
                    "%Y %b %d %H:%M:%S"
                ).isoformat()

            except ValueError:
                continue

            event = {
                "timestamp": timestamp,
                "source": "auth.log",
                "event_type": "authentication_event",
                "hostname": fields["hostname"],
                "process": fields["process"],
                "src_ip": None,
                "src_port": None,
                "username": None,
                "protocol": "SSH",
                "result": "unknown",
                "raw_message": message,
                "line_number": line_number,
                "timestamp_timezone": "unknown"
            }

            failed = FAILED_PASSWORD.search(message)
            accepted = ACCEPTED_PASSWORD.search(message)
            invalid = INVALID_USER.search(message)

            if failed:

                event["username"] = failed.group("username")
                event["src_ip"] = failed.group("ip")
                event["src_port"] = int(failed.group("port"))
                event["result"] = "failure"

                if failed.group("invalid_user"):
                    event["event_type"] = "invalid_user"
                else:
                    event["event_type"] = "authentication_failure"

            elif invalid:

                event["event_type"] = "invalid_user"
                event["result"] = "failure"
                event["username"] = invalid.group("username")
                event["src_ip"] = invalid.group("ip")

            elif accepted:

                event["event_type"] = "authentication_success"
                event["result"] = "success"
                event["username"] = accepted.group("username")
                event["src_ip"] = accepted.group("ip")
                event["src_port"] = int(accepted.group("port"))

            else:
                continue

            events.append(event)

    return events
