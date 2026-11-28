"""Generate the academic CyberOps report for the PyHunter project."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Image, Paragraph, Preformatted, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "reports" / "project-documentation"
OUTPUT = ROOT / "reports" / "PyHunter_CyberOps_Academic_Report.pdf"
WIDTH, HEIGHT = A4
LEFT = 18 * mm
RIGHT = 18 * mm
TOP = 20 * mm
BOTTOM = 17 * mm
BODY_WIDTH = WIDTH - LEFT - RIGHT
PURPLE = colors.HexColor("#52358A")
PURPLE_DARK = colors.HexColor("#31204F")
LAVENDER = colors.HexColor("#F2EFF8")
INK = colors.HexColor("#202838")
MUTED = colors.HexColor("#627084")
LINE = colors.HexColor("#D7DCE5")
TEAL = colors.HexColor("#237E83")
PALE_TEAL = colors.HexColor("#EAF5F4")
PALE_BLUE = colors.HexColor("#EDF3F9")
PALE_GOLD = colors.HexColor("#FBF4E6")
WHITE = colors.white


def build_styles():
    return {
        "body": ParagraphStyle(
            "body", fontName="Helvetica", fontSize=9.1, leading=13.0,
            textColor=INK, alignment=TA_JUSTIFY, spaceAfter=6,
        ),
        "body_small": ParagraphStyle(
            "body_small", fontName="Helvetica", fontSize=8.2, leading=11.2,
            textColor=INK, alignment=TA_JUSTIFY, spaceAfter=4,
        ),
        "body_left": ParagraphStyle(
            "body_left", fontName="Helvetica", fontSize=9.1, leading=13.0,
            textColor=INK, alignment=TA_LEFT, spaceAfter=5,
        ),
        "h1": ParagraphStyle(
            "h1", fontName="Helvetica-Bold", fontSize=19, leading=23,
            textColor=PURPLE_DARK, spaceAfter=9,
        ),
        "h2": ParagraphStyle(
            "h2", fontName="Helvetica-Bold", fontSize=12.2, leading=15,
            textColor=PURPLE, spaceBefore=5, spaceAfter=5,
        ),
        "h3": ParagraphStyle(
            "h3", fontName="Helvetica-Bold", fontSize=9.6, leading=12,
            textColor=TEAL, spaceBefore=4, spaceAfter=3,
        ),
        "caption": ParagraphStyle(
            "caption", fontName="Helvetica-Oblique", fontSize=7.6, leading=9.6,
            textColor=MUTED, alignment=TA_CENTER, spaceAfter=5,
        ),
        "table": ParagraphStyle(
            "table", fontName="Helvetica", fontSize=7.4, leading=9.2,
            textColor=INK, alignment=TA_LEFT,
        ),
        "table_head": ParagraphStyle(
            "table_head", fontName="Helvetica-Bold", fontSize=7.4, leading=9.1,
            textColor=WHITE, alignment=TA_LEFT,
        ),
        "cover": ParagraphStyle(
            "cover", fontName="Helvetica", fontSize=11, leading=15,
            textColor=INK, alignment=TA_CENTER,
        ),
        "cover_title": ParagraphStyle(
            "cover_title", fontName="Helvetica-Bold", fontSize=22, leading=28,
            textColor=PURPLE_DARK, alignment=TA_CENTER,
        ),
        "cover_subtitle": ParagraphStyle(
            "cover_subtitle", fontName="Helvetica", fontSize=12, leading=16,
            textColor=TEAL, alignment=TA_CENTER,
        ),
        "small_center": ParagraphStyle(
            "small_center", fontName="Helvetica", fontSize=8, leading=10,
            textColor=MUTED, alignment=TA_CENTER,
        ),
    }


class Report:
    def __init__(self):
        self.canvas = canvas.Canvas(str(OUTPUT), pagesize=A4, pageCompression=1)
        self.canvas.setTitle(
            "PyHunter: Local Multi-Source Threat Hunting and Investigation Platform"
        )
        self.canvas.setAuthor("Maram Rabboudi")
        self.canvas.setSubject("CyberOps academic project report")
        self.styles = build_styles()
        self.page_number = 0
        self.y = HEIGHT - TOP
        self.started = False

    def _footer(self):
        c = self.canvas
        c.setStrokeColor(LINE)
        c.setLineWidth(0.55)
        c.line(LEFT, 13 * mm, WIDTH - RIGHT, 13 * mm)
        c.setFont("Helvetica", 7.5)
        c.setFillColor(MUTED)
        c.drawString(LEFT, 8.5 * mm, "PyHunter | CyberOps Project Report")
        c.drawRightString(
            WIDTH - RIGHT, 8.5 * mm, f"{self.page_number} / 26"
        )

    def _header(self):
        c = self.canvas
        c.setFont("Helvetica-Bold", 7.6)
        c.setFillColor(PURPLE)
        c.drawString(LEFT, HEIGHT - 11 * mm, "TEK-UP | CYBEROPS")
        c.setFont("Helvetica", 7.2)
        c.setFillColor(MUTED)
        c.drawRightString(WIDTH - RIGHT, HEIGHT - 11 * mm, "PyHunter")
        c.setStrokeColor(LINE)
        c.setLineWidth(0.55)
        c.line(LEFT, HEIGHT - 13 * mm, WIDTH - RIGHT, HEIGHT - 13 * mm)

    def begin_page(self, title=None, section=None):
        if self.started:
            self.canvas.showPage()
        self.started = True
        self.page_number += 1
        self._header()
        self._footer()
        self.y = HEIGHT - TOP - 1
        if section:
            self.canvas.setFont("Helvetica-Bold", 7.2)
            self.canvas.setFillColor(TEAL)
            self.canvas.drawString(LEFT, self.y, section.upper())
            self.y -= 13
        if title:
            self.para(title, "h1", after=5)

    def _check(self, height):
        if self.y - height < BOTTOM + 7:
            raise RuntimeError(
                f"Page {self.page_number} overflowed by "
                f"{BOTTOM + 7 - (self.y - height):.1f} points."
            )

    def para(self, text, style="body", after=None, width=None):
        p = Paragraph(text, self.styles[style])
        available = width or BODY_WIDTH
        _, height = p.wrap(available, HEIGHT)
        self._check(height)
        p.drawOn(self.canvas, LEFT, self.y - height)
        self.y -= height + (
            self.styles[style].spaceAfter if after is None else after
        )
        return height

    def heading(self, text, level=2):
        style = "h2" if level == 2 else "h3"
        return self.para(text, style)

    def table(self, rows, widths, header=True, padding=4):
        converted = []
        for row_index, row in enumerate(rows):
            style = "table_head" if header and row_index == 0 else "table"
            converted.append([
                Paragraph(str(cell), self.styles[style]) for cell in row
            ])
        t = Table(converted, colWidths=widths, repeatRows=1 if header else 0)
        commands = [
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), padding),
            ("RIGHTPADDING", (0, 0), (-1, -1), padding),
            ("TOPPADDING", (0, 0), (-1, -1), padding),
            ("BOTTOMPADDING", (0, 0), (-1, -1), padding),
            ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ]
        if header:
            commands.append(("BACKGROUND", (0, 0), (-1, 0), PURPLE))
            if len(rows) > 1:
                commands.append(("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LAVENDER]))
        else:
            commands.append(("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, LAVENDER]))
        t.setStyle(TableStyle(commands))
        _, height = t.wrap(BODY_WIDTH, HEIGHT)
        self._check(height)
        t.drawOn(self.canvas, LEFT, self.y - height)
        self.y -= height + 8
        return height

    def image(self, path, max_width=BODY_WIDTH, max_height=220, caption=None):
        if not path.exists():
            raise FileNotFoundError(f"Report image missing: {path}")
        flow = Image(str(path))
        scale = min(max_width / flow.imageWidth, max_height / flow.imageHeight)
        flow.drawWidth = flow.imageWidth * scale
        flow.drawHeight = flow.imageHeight * scale
        self._check(flow.drawHeight + (17 if caption else 0))
        flow.drawOn(self.canvas, LEFT + (BODY_WIDTH - flow.drawWidth) / 2,
                    self.y - flow.drawHeight)
        self.y -= flow.drawHeight + 3
        if caption:
            self.para(caption, "caption", after=6)

    def image_pair(self, left_path, left_caption, right_path, right_caption,
                   max_height=130):
        gap = 8
        cell_width = (BODY_WIDTH - gap) / 2
        images = []
        for path in (left_path, right_path):
            if not path.exists():
                raise FileNotFoundError(f"Report image missing: {path}")
            img = Image(str(path))
            scale = min(cell_width / img.imageWidth, max_height / img.imageHeight)
            img.drawWidth = img.imageWidth * scale
            img.drawHeight = img.imageHeight * scale
            images.append(img)
        max_h = max(img.drawHeight for img in images)
        caption_style = self.styles["caption"]
        captions = [
            Paragraph(left_caption, caption_style),
            Paragraph(right_caption, caption_style),
        ]
        caption_heights = [
            captions[i].wrap(cell_width, HEIGHT)[1] for i in range(2)
        ]
        block_height = max_h + 4 + max(caption_heights) + 8
        self._check(block_height)
        for index, img in enumerate(images):
            x = LEFT + index * (cell_width + gap) + (
                cell_width - img.drawWidth
            ) / 2
            img.drawOn(self.canvas, x, self.y - img.drawHeight)
            captions[index].drawOn(
                self.canvas, LEFT + index * (cell_width + gap),
                self.y - max_h - 4 - caption_heights[index],
            )
        self.y -= block_height

    def placeholder(self, label, height=125, width=BODY_WIDTH):
        self._check(height + 12)
        x = LEFT + (BODY_WIDTH - width) / 2
        y = self.y - height
        c = self.canvas
        c.saveState()
        c.setStrokeColor(colors.HexColor("#AAB3C1"))
        c.setDash(4, 3)
        c.roundRect(x, y, width, height, 5, stroke=1, fill=0)
        c.setDash()
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x + width / 2, y + height / 2 + 5, label)
        c.setFont("Helvetica", 7.5)
        c.drawCentredString(
            x + width / 2, y + height / 2 - 9,
            "Reserved space - paste a code-editor screenshot here",
        )
        c.restoreState()
        self.y -= height + 12

    def code(self, text, max_height=115):
        style = ParagraphStyle(
            "codeblock", fontName="Courier", fontSize=7.2, leading=9.2,
            textColor=INK, leftIndent=6, rightIndent=6, borderPadding=6,
        )
        block = Preformatted(text, style, maxLineLength=100)
        _, height = block.wrap(BODY_WIDTH - 12, max_height)
        height += 12
        self._check(height)
        self.canvas.setFillColor(PALE_BLUE)
        self.canvas.setStrokeColor(LINE)
        self.canvas.roundRect(LEFT, self.y - height, BODY_WIDTH, height,
                             4, stroke=1, fill=1)
        block.drawOn(self.canvas, LEFT + 6, self.y - height + 6)
        self.y -= height + 8

    def box(self, text, fill=PALE_TEAL, style="body_left", padding=8):
        p = Paragraph(text, self.styles[style])
        _, height = p.wrap(BODY_WIDTH - 2 * padding, HEIGHT)
        box_height = height + 2 * padding
        self._check(box_height)
        self.canvas.setFillColor(fill)
        self.canvas.setStrokeColor(LINE)
        self.canvas.roundRect(LEFT, self.y - box_height, BODY_WIDTH,
                             box_height, 4, stroke=1, fill=1)
        p.drawOn(self.canvas, LEFT + padding, self.y - padding - height)
        self.y -= box_height + 8

    def close(self):
        if self.page_number != 26:
            raise RuntimeError(f"Expected 26 pages; generated {self.page_number}.")
        self.canvas.save()


def draw_cover(report):
    c = report.canvas
    report.started = True
    report.page_number = 1
    report._footer()
    c.setFillColor(PURPLE)
    c.rect(0, HEIGHT - 8 * mm, WIDTH, 8 * mm, stroke=0, fill=1)
    c.setStrokeColor(LINE)
    c.setLineWidth(1)
    c.roundRect(16 * mm, 31 * mm, WIDTH - 32 * mm, HEIGHT - 48 * mm,
                7 * mm, stroke=1, fill=0)

    center = WIDTH / 2
    y = HEIGHT - 33 * mm
    for line in [
        "Republic of Tunisia",
        "Ministry of Higher Education and Scientific Research",
        "Private Higher School of Technology & Engineering",
        "TEK-UP University",
    ]:
        p = Paragraph(line, report.styles["cover"])
        _, h = p.wrap(WIDTH - 48 * mm, 30 * mm)
        p.drawOn(c, 24 * mm, y - h)
        y -= h + 3

    y -= 18 * mm
    c.setStrokeColor(PURPLE)
    c.setLineWidth(1.2)
    c.line(55 * mm, y, WIDTH - 55 * mm, y)
    y -= 10 * mm
    for label in ["REPORT: PyHunter Project", "CyberOps course"]:
        p = Paragraph(label, report.styles["cover_subtitle"])
        _, h = p.wrap(WIDTH - 40 * mm, 30 * mm)
        p.drawOn(c, 20 * mm, y - h)
        y -= h + 3

    y -= 11 * mm
    p = Paragraph(
        "PYHUNTER: LOCAL MULTI-SOURCE THREAT HUNTING "
        "AND INVESTIGATION PLATFORM",
        report.styles["cover_title"],
    )
    _, h = p.wrap(WIDTH - 42 * mm, 65 * mm)
    p.drawOn(c, 21 * mm, y - h)
    y -= h + 8 * mm
    p = Paragraph(
        "Design, implementation, and verification of a defensive "
        "CyberOps analysis workflow",
        report.styles["cover_subtitle"],
    )
    _, h = p.wrap(WIDTH - 48 * mm, 35 * mm)
    p.drawOn(c, 24 * mm, y - h)
    y -= h + 10 * mm

    meta = [
        ["Academic supervisor", "Oussama Bakali"],
        ["Prepared by", "Maram Rabboudi"],
        ["Course", "CyberOps"],
        ["Academic year", "2026-2027"],
        ["Project", "PyHunter | Multi-source offline threat hunting"],
    ]
    t = Table(meta, colWidths=[48 * mm, 88 * mm], rowHeights=[9 * mm] * 5)
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("TEXTCOLOR", (0, 0), (0, -1), PURPLE),
        ("TEXTCOLOR", (1, 0), (1, -1), INK),
        ("BACKGROUND", (0, 0), (-1, -1), LAVENDER),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    _, th = t.wrapOn(c, WIDTH, HEIGHT)
    t.drawOn(c, center - 68 * mm, 40 * mm)
    c.setFont("Helvetica", 8)
    c.setFillColor(MUTED)
    c.drawCentredString(center, 29 * mm, "Academic project report")


def draw_use_case_diagram(report):
    c = report.canvas
    top = report.y - 7
    x0 = LEFT + 54
    sys_x = LEFT + 120
    sys_y = top - 330
    sys_w = BODY_WIDTH - 135
    sys_h = 310
    c.setStrokeColor(PURPLE)
    c.setLineWidth(1)
    c.roundRect(sys_x, sys_y, sys_w, sys_h, 8, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(PURPLE_DARK)
    c.drawString(sys_x + 10, sys_y + sys_h - 16, "PyHunter web application")

    # Analyst actor
    ax, ay = x0 + 5, sys_y + sys_h / 2
    c.setStrokeColor(INK)
    c.circle(ax, ay + 28, 8, stroke=1, fill=0)
    c.line(ax, ay + 20, ax, ay - 8)
    c.line(ax, ay + 10, ax - 14, ay - 2)
    c.line(ax, ay + 10, ax + 14, ay - 2)
    c.line(ax, ay - 8, ax - 12, ay - 25)
    c.line(ax, ay - 8, ax + 12, ay - 25)
    c.setFont("Helvetica", 8)
    c.drawCentredString(ax, ay - 38, "CyberOps analyst")

    cases = [
        ("Create account / sign in", sys_y + sys_h - 65),
        ("Browse sample evidence", sys_y + sys_h - 112),
        ("Upload PCAP, auth log, EVTX", sys_y + sys_h - 159),
        ("Run analysis and enrichment", sys_y + sys_h - 206),
        ("Review alerts and context", sys_y + sys_h - 253),
        ("Download JSON / CSV / HTML", sys_y + sys_h - 290),
    ]
    center_x = sys_x + sys_w * 0.59
    for label, cy in cases:
        c.setFillColor(LAVENDER)
        c.setStrokeColor(PURPLE)
        c.ellipse(center_x - 93, cy - 13, center_x + 93, cy + 13,
                  stroke=1, fill=1)
        c.setFillColor(INK)
        c.setFont("Helvetica", 7.8)
        c.drawCentredString(center_x, cy - 2.6, label)
        c.setStrokeColor(MUTED)
        c.setDash(2, 2)
        c.line(ax + 18, ay, center_x - 94, cy)
        c.setDash()
    report.y = sys_y - 15
    report.para(
        "Figure 1. UML-style use-case view. The actor is a local analyst; "
        "protected routes require an authenticated session. The system "
        "boundary contains capabilities observed in app.py and the Jinja templates.",
        "caption",
    )


def draw_component_diagram(report):
    c = report.canvas
    top = report.y - 6
    x = LEFT + 2
    box_w = (BODY_WIDTH - 3 * 10) / 4
    heights = {"front": 55, "core": 69, "store": 55}
    row1 = top - 73
    row2 = row1 - 127
    row3 = row2 - 132

    def component(x0, y0, w, h, name, subtitle, fill=LAVENDER):
        c.setFillColor(fill)
        c.setStrokeColor(PURPLE)
        c.roundRect(x0, y0, w, h, 5, stroke=1, fill=1)
        c.setFillColor(PURPLE_DARK)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawCentredString(x0 + w / 2, y0 + h - 15, "<<component>>")
        c.setFont("Helvetica-Bold", 8.2)
        c.drawCentredString(x0 + w / 2, y0 + h - 28, name)
        c.setFillColor(INK)
        c.setFont("Helvetica", 7.1)
        c.drawCentredString(x0 + w / 2, y0 + 8, subtitle)

    def arrow(x1, y1, x2, y2, label=None, dashed=False):
        c.setStrokeColor(TEAL)
        c.setFillColor(TEAL)
        c.setLineWidth(1)
        if dashed:
            c.setDash(3, 2)
        c.line(x1, y1, x2, y2)
        c.setDash()
        c.line(x2, y2, x2 - 4, y2 + 3)
        c.line(x2, y2, x2 - 4, y2 - 3)
        if label:
            c.setFont("Helvetica", 6.7)
            c.setFillColor(MUTED)
            c.drawCentredString((x1 + x2) / 2, (y1 + y2) / 2 + 4, label)

    component(x, row1, 115, heights["front"], "Browser UI",
              "templates + static", PALE_BLUE)
    component(x + 145, row1, 150, heights["front"], "Flask application",
              "routes, session, uploads", LAVENDER)
    component(x + 325, row1, 145, heights["front"], "SQLite account store",
              "user hashes, local", PALE_GOLD)
    arrow(x + 115, row1 + 27, x + 145, row1 + 27, "HTTP")
    arrow(x + 295, row1 + 27, x + 325, row1 + 27, "account")

    labels = [
        ("Evidence readers", "PCAP / auth.log / EVTX"),
        ("Normalizer", "common event schema"),
        ("Detection engine", "PYH-001 / 002 / 003"),
        ("Threat context", "IOC + correlation + risk"),
    ]
    for i, (name, subtitle) in enumerate(labels):
        component(x + i * (box_w + 10), row2, box_w, heights["core"],
                  name, subtitle, PALE_TEAL if i % 2 == 0 else LAVENDER)
    arrow(x + 220, row1, x + box_w / 2, row2 + heights["core"],
          "submit evidence", True)
    for i in range(3):
        arrow(x + i * (box_w + 10) + box_w, row2 + 34,
              x + (i + 1) * (box_w + 10), row2 + 34)

    component(x + 90, row3, 145, heights["store"], "JSON case store",
              "reports/web_<id>.json", PALE_GOLD)
    component(x + 270, row3, 175, heights["store"], "Report exporters",
              "JSON / CSV / standalone HTML", PALE_BLUE)
    arrow(x + 3 * (box_w + 10) + box_w / 2, row2,
          x + 162, row3 + heights["store"], "alerts + events")
    arrow(x + 235, row3 + 27, x + 270, row3 + 27, "serialize")
    report.y = row3 - 10
    report.para(
        "Figure 2. UML component view of the local application. Solid arrows "
        "show analysis/data flow; the dashed arrow shows the request boundary. "
        "The diagram describes the checked-in implementation, not a deployed "
        "enterprise monitoring service.",
        "caption",
    )


def draw_sequence_diagram(report):
    c = report.canvas
    top = report.y - 5
    x_positions = [LEFT + 35, LEFT + 138, LEFT + 250, LEFT + 365, LEFT + 470]
    names = ["Analyst", "Flask", "Readers +\nnormalizer", "Detection +\nintelligence", "Report\nstore"]
    y_top = top - 20
    y_bottom = top - 200
    for x, name in zip(x_positions, names):
        c.setFillColor(PALE_BLUE)
        c.setStrokeColor(PURPLE)
        c.roundRect(x - 37, y_top - 28, 74, 30, 4, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 7)
        for offset, line in enumerate(name.split("\n")):
            c.drawCentredString(x, y_top - 12 - offset * 9, line)
        c.setStrokeColor(LINE)
        c.setDash(3, 3)
        c.line(x, y_top - 30, x, y_bottom)
        c.setDash()

    interactions = [
        (0, 1, "POST /analyze: evidence + session"),
        (1, 2, "validate suffix; save in temp directory"),
        (2, 3, "read -> normalize -> detect"),
        (3, 2, "enrich alerts with source events"),
        (1, 4, "persist JSON case"),
        (4, 1, "report identifier"),
        (1, 0, "redirect to dashboard"),
    ]
    y = y_top - 48
    for src, dst, label in interactions:
        c.setStrokeColor(TEAL)
        c.setFillColor(TEAL)
        c.setLineWidth(0.8)
        start = x_positions[src] + (4 if dst > src else -4)
        end = x_positions[dst] + (-4 if dst > src else 4)
        c.line(start, y, end, y)
        direction = 1 if end > start else -1
        c.line(end, y, end - 4 * direction, y + 3)
        c.line(end, y, end - 4 * direction, y - 3)
        c.setFillColor(INK)
        c.setFont("Helvetica", 6.4)
        c.drawCentredString((start + end) / 2, y + 4, label)
        y -= 22
    report.y = y_bottom - 15
    report.para(
        "Figure 3. Sequence view of one authenticated upload analysis. Error "
        "paths flash a message and return to the dashboard; the pipeline itself "
        "is also callable independently from the web layer.",
        "caption",
    )


def page_2(report):
    report.begin_page("Acknowledgements, abstract, and executive summary")
    report.heading("Acknowledgements")
    report.para(
        "The author thanks the academic supervisor, Oussama Bakali, for "
        "guidance and feedback during the CyberOps project. Appreciation is "
        "also extended to TEK-UP University for the academic framework and "
        "to the open-source maintainers whose libraries support reproducible "
        "security analysis."
    )
    report.heading("Abstract")
    report.para(
        "This report presents PyHunter, a local Python threat-hunting toolkit "
        "and Flask dashboard for analyzing saved Linux authentication logs, "
        "Windows Security EVTX records, and PCAP/PCAPNG network captures. "
        "Source-specific readers extract events, a normalization layer maps "
        "them into a common schema, and three focused rules identify repeated "
        "SSH failures, Windows logon failures, and short-window port scans. "
        "Optional local indicator-of-compromise (IOC) feeds enrich alerts; "
        "correlation, MITRE ATT&CK mapping, transparent risk scoring, and "
        "investigation recommendations add analyst context. The web interface "
        "provides local account registration, evidence upload, sample "
        "simulation, a dashboard, report history, and JSON, CSV, and HTML "
        "exports. Verification used bundled synthetic/project samples and the "
        "repository test suite. A combined sample run produced 19 normalized "
        "events and two alerts; all 33 tests passed. PyHunter is an offline "
        "triage and learning prototype, not a live sensor, incident-response "
        "automation platform, or proof of compromise."
    )
    report.para(
        "<b>Keywords:</b> CyberOps, threat hunting, event normalization, "
        "authentication logs, PCAP, EVTX, IOC, correlation, Flask, incident triage.",
        "body_left",
    )
    report.heading("Executive summary")
    report.para(
        "The project demonstrates a defensible analysis path from saved "
        "evidence to explainable alerts and portable case outputs. Its "
        "architecture is deliberately local and modular: ingestion and "
        "analysis code can be invoked without the dashboard, while the Flask "
        "application offers an accessible workflow for controlled sample "
        "investigation. The strongest verified demonstration combines "
        "cross-format parsing, two detections, and IOC enrichment on a "
        "repeatable sample set. The report also identifies operational limits "
        "that matter before real-world use, including narrow rule coverage, "
        "timezone uncertainty in Linux syslog records, shared local report "
        "storage, and the absence of live collection or response automation."
    )
    report.box(
        "<b>Verified outcome:</b> 19 normalized events, two alerts, one IOC-"
        "enriched alert, and 33 passing automated tests. The risk score is an "
        "investigation-priority heuristic, not a compromise probability.",
        PALE_TEAL,
    )


def page_3(report):
    report.begin_page("Contents")
    rows = [
        ["Section", "Page"],
        ["1. Introduction", "4"],
        ["2. CyberOps context and requirements", "5"],
        ["3. Analyst use cases", "6"],
        ["4. Application architecture", "7-8"],
        ["5. Repository organization", "9"],
        ["6. Evidence ingestion and secure handling", "10-11"],
        ["7. Event normalization", "12"],
        ["8. Detection engineering", "13-14"],
        ["9. Threat-intelligence enrichment", "15"],
        ["10. Correlation and risk context", "16"],
        ["11. Web application and analyst workflow", "17-20"],
        ["12. Reporting and persistence", "20"],
        ["13. Verification strategy", "21-22"],
        ["14. Security, privacy, and safe use", "23"],
        ["15. Limitations, roadmap, and conclusion", "24"],
        ["References and glossary", "25"],
        ["Appendix A. Code screenshots and reserved space", "26"],
    ]
    report.table(rows, [BODY_WIDTH - 42, 42], padding=5)
    report.heading("How to read this report")
    report.para(
        "Chapters 6-10 follow the code path from source readers through "
        "normalization, detection, enrichment, and risk context. Chapters "
        "11-13 describe the analyst-facing application and observed "
        "verification. Diagrams and screenshots are based on the checked-in "
        "project assets; blank, labeled frames are intentional spaces for "
        "additional IDE screenshots."
    )


def page_4(report):
    report.begin_page("1. Introduction", "Project context")
    report.heading("1.1 Background and motivation")
    report.para(
        "Security operations teams routinely inspect evidence produced by "
        "different systems. Linux SSH logs describe authentication outcomes, "
        "Windows Security logs encode logon failures in event records, and "
        "packet captures describe network communication. These sources use "
        "different fields, timestamps, and formats. Without a common "
        "representation, a small investigation may require separate parsing "
        "tools and manual comparison."
    )
    report.para(
        "PyHunter addresses this learning and triage problem by combining "
        "three offline readers with a normalization and detection pipeline. "
        "It emphasizes repeatability: a student can analyze bundled sample "
        "evidence, inspect resulting alerts, and export a compact report "
        "without connecting to production infrastructure or external threat "
        "feeds."
    )
    report.heading("1.2 Problem statement")
    report.para(
        "The project problem is to turn heterogeneous saved security evidence "
        "into a structured, reviewable set of events and prioritized "
        "findings. The system must preserve source context, avoid inventing "
        "missing timestamp certainty, apply understandable rules, and show "
        "why an alert received its risk level. It must also offer a simple "
        "workflow for safe sample-based demonstrations."
    )
    report.heading("1.3 Objectives")
    report.table([
        ["Objective", "Implementation evidence"],
        ["Parse diverse evidence", "PCAP/PCAPNG, Linux auth.log, Windows EVTX readers."],
        ["Unify event shape", "Source-specific normalization with event identifiers and raw context."],
        ["Detect focused behavior", "SSH brute force, port scanning, repeated Windows logon failures."],
        ["Add analyst context", "Local IOC matching, cross-source correlation, ATT&CK mapping, risk factors."],
        ["Support investigation", "Flask dashboard, sample library, JSON/CSV/HTML report downloads."],
        ["Validate repeatably", "Bundled samples and automated pytest suite."],
    ], [115, BODY_WIDTH - 115], padding=4)
    report.heading("1.4 Scope")
    report.para(
        "The deliverable is a local/offline analysis prototype. It parses "
        "user-selected files or included samples; it does not collect live "
        "telemetry, monitor hosts continuously, block traffic, quarantine "
        "systems, or claim forensic completeness. Findings guide validation "
        "by a human analyst."
    )


def page_5(report):
    report.begin_page("2. CyberOps context and requirements", "Operational framing")
    report.heading("2.1 Place in the CyberOps workflow")
    report.para(
        "PyHunter fits the evidence review and initial triage portion of an "
        "operations workflow. An analyst obtains a saved artifact, selects "
        "the correct input type, runs parsing and rules, reviews supporting "
        "events and contextual enrichment, then exports findings for "
        "documentation. It does not replace alert intake, asset inventory, "
        "case management, or response authorization."
    )
    report.table([
        ["Stage", "Analyst activity", "PyHunter contribution"],
        ["Prepare", "Select an authorized file and suitable IOC feed.", "Sample library and upload controls."],
        ["Parse", "Confirm the source and parsing result.", "PCAP, Linux auth, and Windows EVTX readers."],
        ["Triage", "Review behavior, time, source, and affected evidence.", "Threshold rules and related event IDs."],
        ["Enrich", "Check indicator and cross-source context.", "Local IOC matching, ATT&CK tags, correlation."],
        ["Record", "Preserve a portable summary for follow-up.", "JSON case plus CSV/HTML export."],
    ], [52, 200, BODY_WIDTH - 252], padding=4)
    report.heading("2.2 Functional requirements")
    report.para(
        "FR-1: accept one or more supported saved evidence files. FR-2: reject "
        "unsupported filename suffixes and keep uploaded files in a temporary "
        "working directory during analysis. FR-3: produce a common event "
        "representation. FR-4: run enabled detection rules and preserve "
        "related event references. FR-5: optionally enrich using a local IOC "
        "JSON feed. FR-6: display summaries and findings to an authenticated "
        "user. FR-7: persist a JSON result and provide JSON, CSV, and HTML "
        "downloads."
    )
    report.heading("2.3 Non-functional requirements")
    report.para(
        "The implementation favors local execution, reproducibility, "
        "readability, and modularity. Parsing errors should be visible rather "
        "than silently presented as clean evidence. Because this is a "
        "prototype, the report treats performance, multi-user isolation, "
        "retention, and production hardening as open operational concerns "
        "rather than established guarantees."
    )
    report.box(
        "<b>Trust boundary:</b> inputs are untrusted files even when selected "
        "from the bundled sample library. The prototype applies extension "
        "checks and a request-size limit, but does not claim comprehensive "
        "malware scanning or resource-exhaustion protection.",
        PALE_GOLD,
    )


def page_6(report):
    report.begin_page("3. Analyst use cases", "UML use-case view")
    report.para(
        "The primary actor is a CyberOps analyst working with local evidence. "
        "Registration and login guard the dashboard workflow. Once signed in, "
        "the analyst may browse samples, upload evidence, run analysis, "
        "inspect results, and download an output representation."
    )
    draw_use_case_diagram(report)
    report.heading("3.1 Preconditions and outcomes")
    report.table([
        ["Use case", "Precondition", "Expected outcome"],
        ["Analyze upload", "Authenticated session; at least one supported file.", "Saved result and dashboard redirect; visible error on failure."],
        ["Run simulation", "At least one selected bundled sample exists.", "Repeatable result tied to selected source types."],
        ["Review report", "Report identifier exists in local report store.", "Summary and downloadable JSON, CSV, or HTML."],
        ["Download sample", "Authenticated session; catalog item available.", "Original sample file returned as attachment."],
    ], [75, 195, BODY_WIDTH - 270], padding=4)
    report.para(
        "Authentication is implemented in app.py through a login_required "
        "decorator. The diagram does not imply role-based access control: "
        "the current interface has a single authenticated-user role."
    )


def page_7(report):
    report.begin_page("4. Application architecture", "UML component view")
    report.para(
        "The architecture separates browser-facing routes from parsers and "
        "analysis logic. Flask orchestrates requests but delegates evidence "
        "processing to the pipeline. The processing modules return Python "
        "dictionaries; a JSON case is persisted and later rendered into "
        "download formats. The system is deployed as one local process, not "
        "as a distributed service."
    )
    draw_component_diagram(report)
    report.heading("4.1 Component responsibilities")
    report.table([
        ["Component", "Responsibility"],
        ["Browser UI", "Jinja templates and static assets for authentication, upload, simulation, and reports."],
        ["Flask application", "Routes, session checks, temporary upload handling, result lookup, and downloads."],
        ["Ingestion and normalization", "Convert each file format into typed source events and one common event shape."],
        ["Detection and threat context", "Apply rules, correlate related records, match IOC indicators, and explain risk."],
        ["Local persistence and exporters", "Store JSON cases under reports/ and generate JSON, CSV, and HTML downloads."],
    ], [124, BODY_WIDTH - 124], padding=4)


def page_8(report):
    report.begin_page("4.2 Processing sequence and event contract", "Data flow")
    report.para(
        "A web analysis begins at POST /analyze. The web layer validates "
        "filename suffixes, copies uploaded inputs into a temporary directory, "
        "and calls run_full_pipeline. The pipeline reads selected sources, "
        "normalizes events, evaluates detections, loads the configured local "
        "feed, enriches alerts, and returns a structured result. The route "
        "persists that result under a generated report identifier."
    )
    draw_sequence_diagram(report)
    report.heading("4.3 Normalized event contract")
    report.table([
        ["Field group", "Representative fields", "Purpose"],
        ["Identity", "event_id, source_type", "Stable event reference and evidence provenance."],
        ["Time", "timestamp, timestamp_timezone", "Normalized time while retaining uncertainty."],
        ["Network", "source_ip, destination_ip, ports, protocol", "Traffic and indicator matching context."],
        ["Authentication", "username, action, outcome, host", "Login activity and account context."],
        ["Evidence", "raw_event, metadata", "Preserve source-specific fields for analyst review."],
    ], [72, 174, BODY_WIDTH - 246], padding=3)


def page_9(report):
    report.begin_page("5. Repository organization", "Code map")
    report.para(
        "The repository is arranged around a small application entry point "
        "and a `pyhunter` package. This layout makes the parsing and "
        "detection functions independently testable while keeping templates, "
        "sample evidence, and exported reports visible at the project root."
    )
    report.table([
        ["Path", "Role in the system"],
        ["app.py", "Flask routes, local account database, upload validation, sample simulation, persistence, and report downloads."],
        ["pyhunter/pipeline.py", "Connects source readers, normalization, detection, and threat-context stages."],
        ["pyhunter/ingestion/", "authlog_reader.py, evtx_reader.py, pcap_reader.py."],
        ["pyhunter/normalization/event_normalizer.py", "Common event schema, IP/timestamp normalization, deterministic IDs."],
        ["pyhunter/detection/", "Detection orchestration in engine.py and focused rules in rules.py."],
        ["pyhunter/intelligence/", "IOC loading/matching, alert enrichment, correlation, ATT&CK mapping, risk and recommendations."],
        ["pyhunter/reporting/", "Case-building and standalone CSV/HTML/JSON reporting helpers."],
        ["templates/ and static/", "Jinja pages and client-side styles/theme behavior."],
        ["data/samples/ and data/intelligence/", "Bundled synthetic/test inputs and default local IOC feed."],
        ["tests/", "Reader, normalization, detection, and intelligence tests."],
        ["reports/project-documentation/", "Walkthrough screenshots and this report's source images."],
    ], [150, BODY_WIDTH - 150], padding=3.5)
    report.heading("5.1 Main entry points")
    report.code(
        "python app.py                         # local dashboard at 127.0.0.1:5000\n"
        "python -m pytest -q                   # automated tests\n"
        "python scripts/run_pipeline.py       # command-line pipeline example\n"
        "python scripts/run_detection.py      # detection example"
    )
    report.para(
        "The dashboard defaults to loopback and debug mode is disabled in "
        "the executable entry point. Production deployment, TLS termination, "
        "and service supervision are outside the checked-in deployment model."
    )


def page_10(report):
    report.begin_page("6. Evidence ingestion", "Source adapters")
    report.para(
        "Each reader has a narrow responsibility: open one format, extract "
        "security-relevant fields, and return a list of dictionaries. "
        "Normalization happens later, so parsers can retain details specific "
        "to their source."
    )
    report.table([
        ["Reader", "Input and extraction", "Important behavior"],
        ["authlog_reader.py", "Syslog-style Linux authentication text; failed password, invalid-user, and accepted SSH records.", "Requires parseable month/day/time header; assigns current year when no year is supplied; timezone remains unknown."],
        ["evtx_reader.py", "Windows Security EVTX; XML event records with Event ID 4625.", "Extracts account, IP, host, logon type, status, and process fields; malformed XML records are skipped."],
        ["pcap_reader.py", "PCAP/PCAPNG via Scapy; IPv4/IPv6, TCP/UDP ports, flags, and DNS query.", "Packets without an IP layer are skipped; timestamps are generated in UTC."],
    ], [83, 189, BODY_WIDTH - 272], padding=4)
    report.heading("6.1 Failure and evidence handling")
    report.para(
        "The readers raise FileNotFoundError for absent files. PCAP and EVTX "
        "reader failures are wrapped as RuntimeError with the underlying "
        "exception chained. The Linux reader uses UTF-8 replacement for "
        "undecodable bytes and skips lines that do not match supported "
        "patterns. These are parser scope boundaries: unrecognized records "
        "are not equivalent to evidence that no suspicious activity occurred."
    )
    report.heading("6.2 Processing boundaries")
    report.para(
        "The dashboard saves uploads into a TemporaryDirectory and passes "
        "paths to the pipeline; the source files are removed when the "
        "temporary context exits. The stored JSON result contains parsed "
        "events and alerts, including raw_event fields, so results may still "
        "retain sensitive source content and should be handled accordingly."
    )
    report.box(
        "Supported types in app.py: .pcap / .pcapng, .log / .txt, .evtx, "
        "and optional .json IOC feed. Flask request size is capped at "
        "128 MiB. Extension checking is input hygiene, not file-content "
        "verification.",
        PALE_BLUE,
    )


def page_11(report):
    report.begin_page("6.3 Web intake and authentication", "Application boundary")
    report.para(
        "The Flask layer keeps request concerns outside the reusable pipeline. "
        "Registration validates username length and permitted characters, "
        "checks a minimum password length, and stores a Werkzeug-generated "
        "password hash in SQLite. Login uses parameterized SQL and "
        "check_password_hash. Protected routes use login_required."
    )
    report.para(
        "Uploads pass through Werkzeug secure_filename before storage, are "
        "checked against an allowlist by input kind, and are written under "
        "kind-prefixed names in a temporary directory. The application "
        "configures HttpOnly and SameSite=Lax session cookies. The secret key "
        "can be supplied using PYHUNTER_SECRET_KEY; absent that environment "
        "variable, the process generates a random key."
    )
    report.image(
        ASSETS / "code-screenshots" / "02-app-auth.jpg",
        max_height=145,
        caption="Figure 4. Existing code screenshot: application authentication and request handling.",
    )
    report.placeholder("Additional upload-validation code screenshot", height=105)
    report.box(
        "<b>Operational note:</b> a randomly generated secret key invalidates "
        "existing sessions after process restart. Configure a stable secret "
        "outside source control for a persistent local deployment.",
        PALE_GOLD,
    )


def page_12(report):
    report.begin_page("7. Event normalization", "Common representation")
    report.para(
        "The normalizer is an explicit adapter between source-specific "
        "reader dictionaries and downstream detection rules. It standardizes "
        "IP addresses with Python's ipaddress module, records UTC only when "
        "a timestamp has timezone information, preserves raw source data, "
        "and derives a deterministic 16-character SHA-256 prefix from "
        "serialized source content."
    )
    report.table([
        ["Source event", "Normalized fields", "Semantics"],
        ["PCAP", "source_type=pcap; category=network; network_connection", "Endpoints, ports, protocol, TCP flags, DNS metadata."],
        ["Linux auth", "source_type=linux_auth; category=authentication; ssh_authentication", "SSH login outcome, username, source IP, host and raw message."],
        ["Windows EVTX", "source_type=windows_evtx; category=authentication; windows_logon_failure", "4625 event, username, source IP, host and Windows status metadata."],
    ], [85, 180, BODY_WIDTH - 265], padding=4)
    report.heading("7.1 Timestamp certainty")
    report.para(
        "normalize_timestamp converts numeric epochs to UTC and timezone-aware "
        "datetimes to ISO-8601 UTC strings ending in Z. A timezone-naive "
        "datetime remains naive and is marked `unknown`; missing or invalid "
        "values become null and `unknown`. Detection windows exclude events "
        "without parseable timestamps and avoid comparing aware and naive "
        "timestamps."
    )
    report.heading("7.2 Why preserve raw_event?")
    report.para(
        "The normalized schema gives rules stable field names without "
        "discarding source-specific evidence. The raw payload and metadata "
        "allow analysts to revisit values such as line number, Windows event "
        "code, DNS query, or process information. This improves explainability "
        "but increases the sensitivity of stored case files."
    )
    report.code(
        "{'event_id': 'deterministic-id', 'timestamp': '...Z',\n"
        " 'timestamp_timezone': 'UTC', 'source_type': 'pcap',\n"
        " 'event_category': 'network', 'source_ip': '192.0.2.10',\n"
        " 'destination_ip': '198.51.100.4', 'outcome': 'unknown',\n"
        " 'raw_event': {...}, 'metadata': {'tcp_flags': 'S'}}",
        max_height=104,
    )


def page_13(report):
    report.begin_page("8. Detection engineering", "Focused behavioral rules")
    report.para(
        "The detection engine runs three independent functions against "
        "normalized events. Alerts include a rule identifier, title, "
        "severity, source IP, count, first/last seen times, related event "
        "IDs, status, and metadata."
    )
    report.table([
        ["Rule", "Behavior and default threshold", "Severity"],
        ["PYH-001", "At least 5 failed Linux SSH authentication events from one source IP within 5 minutes.", "High"],
        ["PYH-002", "At least 8 distinct destination ports contacted by one source IP within 1 minute.", "Medium"],
        ["PYH-003", "At least 5 failed Windows EVTX logons from one source IP within 5 minutes.", "Medium"],
    ], [55, BODY_WIDTH - 125, 70], padding=5)
    report.heading("8.1 Sliding-window logic")
    report.para(
        "For each rule, candidate events are grouped by source IP and sorted "
        "by parsed timestamp. Each timestamp is considered as a window "
        "start; matching records within the configured duration are "
        "collected. A qualifying window creates an alert and the rule stops "
        "searching further windows for that source. The detection engine "
        "deduplicates overlapping results by (rule_id, source_ip), retaining "
        "the alert with the greatest event_count."
    )
    report.heading("8.2 Analyst interpretation")
    report.para(
        "These rules intentionally describe observable behaviors rather "
        "than confirm malicious intent. A legitimate scanner, automation "
        "system, test activity, or misconfigured client can satisfy a "
        "threshold. Conversely, slow-and-low attempts, distributed activity, "
        "missing timestamps, unknown IPs, and unsupported log formats may "
        "evade these rules. Rule tuning requires environment context and "
        "review of linked raw evidence."
    )
    report.box(
        "<b>Do not treat severity as certainty.</b> PYH-001 is labeled high "
        "because its configured behavior is potentially important; it does "
        "not mean an account was compromised.",
        PALE_GOLD,
    )


def page_14(report):
    report.begin_page("8.3 Pipeline orchestration", "Code walkthrough")
    report.para(
        "run_full_pipeline in pyhunter/pipeline.py is the principal reusable "
        "orchestration function. It runs ingestion and normalization, sends "
        "the resulting events to the detection engine, loads a local IOC "
        "feed, enriches alerts, adds threat context, then returns events, "
        "alerts, and summary counters."
    )
    report.image(
        ASSETS / "code-screenshots" / "03-pipeline.jpg",
        max_height=145,
        caption="Figure 5. Existing code screenshot: pipeline stage orchestration.",
    )
    report.heading("8.4 Simplified control flow")
    report.code(
        "events = run_ingestion_pipeline(pcap_path, authlog_path, evtx_path)\n"
        "alerts = run_detection_engine(events)\n"
        "feed = load_ioc_feed(ioc_feed_path)\n"
        "alerts = enrich_alerts(alerts, events, feed['indicators'])\n"
        "alerts = enrich_threat_context(alerts, events)\n"
        "return {'events': events, 'alerts': alerts, 'summary': counts}"
    )
    report.placeholder("Additional pipeline / rule implementation screenshot", height=112)
    report.para(
        "The command-line scripts and Flask route call the same package "
        "pipeline. This avoids separate rule logic for the UI and standalone "
        "examples."
    )


def page_15(report):
    report.begin_page("9. Threat-intelligence enrichment", "Local IOC workflow")
    report.heading("9.1 Feed validation")
    report.para(
        "The feed loader expects a JSON object with an `indicators` list. "
        "Entries must be objects with both `type` and `indicator`. Indicators "
        "with absent expiration remain eligible; invalid, timezone-naive, "
        "or expired expiration timestamps are excluded. The loader returns "
        "valid, total, and expired counts and preserves other feed metadata."
    )
    report.heading("9.2 Indexing and matching")
    report.para(
        "The matcher builds lookup dictionaries for IP, domain, and SHA-256 "
        "indicator types. IP values are canonicalized with ipaddress; domain "
        "values are lowercased and stripped of a trailing dot. Event source "
        "and destination IPs are checked, as is a DNS query in metadata. "
        "For each alert, the enricher visits related_event_ids, finds the "
        "referenced events, and deduplicates matches by type, indicator, and "
        "matched field."
    )
    report.table([
        ["Indicator type", "Event location checked", "Result recorded"],
        ["IP address", "source_ip and destination_ip", "Matched value, field, indicator metadata."],
        ["Domain", "metadata.dns_query (or query)", "Normalized domain and matched field."],
        ["SHA-256", "Index supported; no event hash field is matched in match_event_iocs.", "Feed type is accepted but current matcher does not evaluate event-file hashes."],
    ], [83, 177, BODY_WIDTH - 260], padding=4)
    report.heading("9.3 Interpretation and limitations")
    report.para(
        "IOC enrichment is local and deterministic; this implementation "
        "does not query a reputation service or update feeds automatically. "
        "An indicator match is contextual evidence, not proof of malicious "
        "activity. Feed provenance, confidence, reliability, freshness, and "
        "false-positive potential should be reviewed by the analyst."
    )
    report.box(
        "Bundled feed and sample IOC data are synthetic/project test values. "
        "Use an authorized and maintained feed for operational investigations.",
        PALE_TEAL,
    )


def page_16(report):
    report.begin_page("10. Correlation, ATT&CK, and risk context", "Alert enrichment")
    report.heading("10.1 Cross-source correlation")
    report.para(
        "For each alert with a source IP, the correlation engine selects "
        "its related events as seed observations, then searches all events "
        "for the same source IP within a default 10-minute distance from a "
        "seed timestamp. Only comparable aware/naive timestamps are "
        "compared. Correlation is marked true only if the resulting set "
        "contains more than one source_type."
    )
    report.heading("10.2 ATT&CK mapping and recommendations")
    report.para(
        "The rule map associates PYH-001 and PYH-003 with MITRE ATT&CK "
        "T1110 Brute Force / Credential Access, and PYH-002 with T1046 "
        "Network Service Discovery / Discovery. Rule-specific recommendations "
        "direct analysts to review related authentication records, source "
        "activity, contacted services, and corroborating observations."
    )
    report.heading("10.3 Explainable risk score")
    report.table([
        ["Factor", "Scoring behavior"],
        ["Base severity", "Low 15; Medium 30; High 45; Critical 60."],
        ["IOC evidence", "Up to 20 points based on the strongest matched indicator's confidence and source reliability."],
        ["Cross-source corroboration", "10 points per additional source type, capped at 20."],
        ["Evidence volume", "2 points per additional event, capped at 10."],
        ["Final level", "Low below 35; Medium 35-59; High 60-79; Critical 80-100."],
    ], [115, BODY_WIDTH - 115], padding=4)
    report.para(
        "The score is capped at 100 and includes a factor-by-factor "
        "breakdown. `is_probability` is explicitly false. A score prioritizes "
        "review; it is not calibrated to a compromise probability, severity "
        "standard, or business impact model."
    )


def page_17(report):
    report.begin_page("11. Web application and analyst workflow", "Flask interface")
    report.heading("11.1 Route and page responsibilities")
    report.table([
        ["Route or template", "Purpose"],
        ["/register and /login", "Create local account and authenticate."],
        ["/", "Welcome page and project scope."],
        ["/dashboard", "Summary cards, evidence upload, simulation controls, and findings."],
        ["/samples", "Sample catalog and download links."],
        ["/reports", "History of saved JSON case results."],
        ["/report/<id>/<kind>", "Download JSON, CSV, or standalone HTML output."],
    ], [155, BODY_WIDTH - 155], padding=4)
    report.heading("11.2 Analyst workflow")
    report.para(
        "After signing in, an analyst either chooses an included sample "
        "simulation or uploads one or more supported files. The dashboard "
        "shows event and alert counts, high-risk alerts, and IOC-enrichment "
        "summary, then presents findings and report-download actions. The "
        "sample library explains each synthetic input and offers direct "
        "downloads for reproducible parsing experiments."
    )
    report.heading("11.3 Local identity and session behavior")
    report.para(
        "Accounts are stored in data/pyhunter_users.sqlite3. Passwords are "
        "stored as Werkzeug password hashes rather than plaintext. Flask "
        "sessions keep a user identifier and username, and logout clears "
        "the session. The cookie is configured HttpOnly and SameSite=Lax; "
        "the application binds to 127.0.0.1 by default."
    )
    report.box(
        "This is a local demonstration interface. It does not implement "
        "organization identity federation, MFA, role separation, account "
        "recovery, or secure multi-tenant case ownership.",
        PALE_GOLD,
    )


def page_18(report):
    report.begin_page("11.4 Interface: project scope and dashboard", "Application evidence")
    report.para(
        "The welcome page introduces the tool's purpose and supported "
        "sources; the dashboard is the main workspace for analysis. The "
        "dashboard places summary context alongside upload and sample-run "
        "controls so an analyst can connect an observed alert with the run "
        "that generated it."
    )
    report.image_pair(
        ASSETS / "screenshots" / "01-project-overview.jpg",
        "Figure 6. Mission, supported evidence, and scope.",
        ASSETS / "screenshots" / "02-dashboard.jpg",
        "Figure 7. Dashboard summary, upload, and simulation controls.",
        max_height=148,
    )
    report.heading("Observed UI principles")
    report.para(
        "The screenshots use the bundled local preview identity and project "
        "sample data. They document the interface rather than a production "
        "deployment. Evidence upload is limited by the configured request "
        "size and allowed suffixes; parsing still depends on the underlying "
        "reader supporting the artifact's internal structure."
    )


def page_19(report):
    report.begin_page("11.5 Interface: sample library and simulation", "Application evidence")
    report.para(
        "The sample library supports controlled learning without requiring "
        "live security data. Its catalog includes port-scan PCAP, baseline "
        "and brute-force SSH logs, mixed and distributed sign-in activity, "
        "IOC-linked authentication data, Windows EVTX, and a sample IOC "
        "feed. Simulation uses selected bundled PCAP, synthetic SSH, and "
        "Windows Security examples."
    )
    report.image_pair(
        ASSETS / "screenshots" / "03-sample-library.jpg",
        "Figure 8. Sample library with source descriptions and download actions.",
        ASSETS / "screenshots" / "04-simulation-summary.jpg",
        "Figure 9. Combined sample-run summary; verified pipeline output is described in Chapter 13.",
        max_height=148,
    )
    report.heading("Reproducibility")
    report.para(
        "Sample files are stored under data/samples/. The provided simulation "
        "path uses the default local feed unless a custom IOC JSON file is "
        "uploaded with an analysis. The sample input files are not modified "
        "by the analysis workflow."
    )


def page_20(report):
    report.begin_page("12. Findings and report library", "Application evidence")
    report.para(
        "The results view presents alert title, severity, source IP, event "
        "count, time context, and report actions. The report library lists "
        "saved runs with timestamps and event/alert counts. Together they "
        "support a lightweight case-review and handoff workflow."
    )
    report.image_pair(
        ASSETS / "screenshots" / "05-detection-findings.jpg",
        "Figure 10. Detection findings and alert context.",
        ASSETS / "screenshots" / "06-report-library.jpg",
        "Figure 11. Saved report history and available formats.",
        max_height=148,
    )
    report.heading("12.1 Case identity and storage")
    report.para(
        "The web route creates a 12-character hexadecimal report identifier "
        "and writes `reports/web_<id>.json`. This local result includes "
        "normalized events, alert metadata, and summary counts. The report "
        "history enumerates files matching `web_*.json`; it is not a "
        "multi-user database with ownership or retention metadata."
    )
    report.box(
        "Before using real evidence, define access controls and retention "
        "for the reports directory. Parsed raw events may include usernames, "
        "addresses, and other sensitive context.",
        PALE_GOLD,
    )


def page_21(report):
    report.begin_page("13. Verification strategy", "Testing")
    report.heading("13.1 Verification approach")
    report.para(
        "Verification combines focused unit tests with an end-to-end "
        "sample-pipeline run. Unit tests cover individual readers, "
        "normalization behavior, detection thresholds, and intelligence "
        "logic. The combined pipeline test uses sample.pcap, "
        "simulation_auth.log, Security.evtx, and data/intelligence/iocs.json."
    )
    report.table([
        ["Area", "Evidence source", "Verification purpose"],
        ["Linux auth parser", "tests/test_authlog_reader.py", "Supported SSH outcomes and parsing behavior."],
        ["EVTX reader", "tests/test_evtx_reader.py", "Windows failed-logon extraction."],
        ["PCAP reader", "tests/test_pcap_reader.py", "Network field extraction from packet captures."],
        ["Normalization", "tests/test_event_normalizer.py", "Common event fields and timestamp/IP behavior."],
        ["Detection", "tests/test_detection.py", "Rule thresholds and alert structure."],
        ["Intelligence", "tests/test_intelligence.py; tests/test_advanced_intelligence.py", "IOC handling, correlation, risk, and related context."],
    ], [95, 190, BODY_WIDTH - 285], padding=4)
    report.heading("13.2 Reproduction commands")
    report.code(
        "python -m pytest -q\n"
        "python scripts/run_pipeline.py\n"
        "python app.py"
    )
    report.para(
        "The test run recorded for this report completed with 33 passing "
        "tests. Passing tests show expected behavior for tested cases; they "
        "do not establish full parser coverage, security certification, or "
        "production performance."
    )


def page_22(report):
    report.begin_page("13.3 Verified sample results", "Observed output")
    report.para(
        "A fresh combined run of the bundled PCAP, synthetic SSH log, and "
        "Windows Security sample produced the following output. Values below "
        "come from the pipeline execution during report generation."
    )
    report.table([
        ["Metric", "Observed value"],
        ["Normalized events", "19"],
        ["Alerts", "2"],
        ["IOC feed indicators loaded", "2"],
        ["IOC-enriched alerts", "1"],
        ["Critical risk alerts", "0"],
        ["Cross-source correlated alerts", "0"],
        ["Automated test suite", "33 passed"],
    ], [220, BODY_WIDTH - 220], padding=5)
    report.heading("13.4 Alert observations")
    report.table([
        ["Rule", "Finding", "Observed evidence"],
        ["PYH-001", "Possible SSH brute-force activity | High", "6 failed SSH attempts; source 198.51.100.23; IOC enriched; risk score 72."],
        ["PYH-002", "Possible port scanning activity | Medium", "10 distinct destination ports; source 192.168.1.20; no IOC match; risk score 40."],
    ], [60, 170, BODY_WIDTH - 230], padding=5)
    report.para(
        "The IP values are demonstration data from the included sample "
        "artifacts. The two alerts represent distinct rule detections; the "
        "run did not produce cross-source correlation because their "
        "associated evidence did not satisfy the implementation's same-IP "
        "and time-window criteria."
    )
    report.box(
        "Observed results are reproducible only with the same sample files, "
        "feed, and rule configuration. They are illustrative test outcomes, "
        "not a benchmark or claim about a real environment.",
        PALE_TEAL,
    )


def page_23(report):
    report.begin_page("14. Security, privacy, and safe use", "CyberOps considerations")
    report.heading("14.1 Protective controls present")
    report.table([
        ["Control", "Implementation evidence", "Residual consideration"],
        ["Password storage", "Werkzeug generate_password_hash / check_password_hash.", "Password policy is a basic minimum length; no MFA or account lifecycle."],
        ["Database query", "Parameterized SQLite insert and username lookup.", "Local account store has no role or tenant model."],
        ["Upload name handling", "secure_filename, suffix allowlist, temporary directory.", "Suffix is not content validation; parser resource limits are not comprehensive."],
        ["Request size", "MAX_CONTENT_LENGTH = 128 MiB.", "Does not bound CPU/memory consumed by complex inputs."],
        ["Session cookie", "HttpOnly and SameSite=Lax.", "Secure-cookie flag is not configured; app runs as local HTTP by default."],
        ["Loopback default", "app.run host 127.0.0.1, debug=False.", "Changing bind address requires deployment controls and TLS."],
    ], [82, 176, BODY_WIDTH - 258], padding=4)
    report.heading("14.2 Evidence confidentiality and integrity")
    report.para(
        "Report JSON persists full normalized events, including raw_event "
        "content. Anyone with filesystem access to the project can potentially "
        "read these local report files. The application enumerates report "
        "files globally and does not associate them with an authenticated "
        "user, so login is not equivalent to per-user case authorization. "
        "Use synthetic inputs for demonstrations; for sensitive evidence, "
        "apply operating-system permissions, a defined retention policy, "
        "and controlled backups."
    )
    report.heading("14.3 Safe operational use")
    report.para(
        "Only analyze data you are authorized to handle. Keep original "
        "evidence immutable outside the application and document its "
        "provenance and collection context. Validate every detection against "
        "the underlying events and independent telemetry before taking "
        "response action. PyHunter does not change hosts or network controls."
    )


def page_24(report):
    report.begin_page("15. Limitations, roadmap, and conclusion", "Closing assessment")
    report.heading("15.1 Current limitations")
    report.table([
        ["Area", "Current boundary"],
        ["Collection", "Offline file analysis only; no live endpoint, network, or cloud telemetry."],
        ["Detection coverage", "Three focused rules; no broad behavior analytics, baselining, or rule authoring UI."],
        ["Time semantics", "Linux syslog year is inferred; timezone is unknown unless present in source data."],
        ["IOC support", "Local feed only; event matching currently covers IP and DNS domain values, not file hashes."],
        ["Correlation", "Same source IP and a 10-minute event window; no entity resolution or complex sequence model."],
        ["Application security", "No CSRF framework, rate limiting, MFA, roles, per-user report isolation, or automated retention."],
        ["Forensic assurance", "No chain-of-custody, integrity signing, or immutable evidence store."],
    ], [102, BODY_WIDTH - 102], padding=4)
    report.heading("15.2 Suggested next steps")
    report.para(
        "A responsible extension path would first add per-user case ownership, "
        "CSRF protection, secure deployment configuration, and bounded "
        "processing for untrusted files. Next, expand timestamp/source "
        "metadata and parser coverage, add tests for malformed and large "
        "inputs, and provide configurable rule thresholds with rationale. "
        "Finally, add evidence hashing and provenance records, document "
        "retention, and evaluate detection quality on representative "
        "authorized datasets before connecting any live collection."
    )
    report.heading("15.3 Conclusion")
    report.para(
        "PyHunter provides a clear educational demonstration of a "
        "multi-source CyberOps workflow: parse saved evidence, normalize "
        "events, detect focused behaviors, enrich findings, and produce "
        "portable reports. The modular design and passing tests support "
        "reproducible experimentation. Its value is as an analyst aid and "
        "learning platform; reliable operational adoption requires broader "
        "coverage, stronger case access controls, resource safeguards, and "
        "human validation of every alert."
    )
    report.box(
        "<b>Final assessment:</b> the implemented pipeline is verified on "
        "bundled examples; the application is not represented as a "
        "production-ready SIEM or autonomous incident-response system.",
        PALE_TEAL,
    )


def page_25(report):
    report.begin_page("References and glossary", "Sources")
    report.heading("References")
    references = [
        "1. PuHunter repository. README.md, app.py, pyhunter/pipeline.py, and package modules. Project source and bundled samples.",
        "2. Flask Documentation. Application, request, session, and response APIs. https://flask.palletsprojects.com/",
        "3. Werkzeug Documentation. Password hashing and secure_filename utilities. https://werkzeug.palletsprojects.com/",
        "4. Scapy Documentation. Packet dissection and PCAP reading. https://scapy.readthedocs.io/",
        "5. python-evtx project documentation and package source. Windows EVTX record access.",
        "6. MITRE ATT&CK. T1110: Brute Force. https://attack.mitre.org/techniques/T1110/",
        "7. MITRE ATT&CK. T1046: Network Service Discovery. https://attack.mitre.org/techniques/T1046/",
        "8. NIST Special Publication 800-61 Rev. 2. Computer Security Incident Handling Guide. https://doi.org/10.6028/NIST.SP.800-61r2",
        "9. Project documentation assets: reports/project-documentation/README.md and its screenshots directory.",
    ]
    for item in references:
        report.para(item, "body_small")
    report.heading("Glossary")
    report.table([
        ["Term", "Meaning in this report"],
        ["ATT&CK", "MITRE knowledge base of adversary tactics and techniques."],
        ["IOC", "Indicator of compromise; an observable value used as investigation context."],
        ["Normalization", "Mapping source-specific events into a shared field structure."],
        ["PCAP", "Packet capture file containing recorded network packets."],
        ["Risk score", "Explainable prioritization heuristic; explicitly not a probability."],
        ["Triage", "Initial analyst review to prioritize and validate evidence."],
    ], [88, BODY_WIDTH - 88], padding=3.5)
    report.para(
        "The report distinguishes verified repository behavior from proposed "
        "improvements. Screenshots are project assets captured from the local "
        "application using sample data.",
        "body_small",
    )


def page_26(report):
    report.begin_page("Appendix A. Code screenshots and reserved space", "Implementation evidence")
    report.para(
        "The repository contains three pre-captured code views. They provide "
        "visual anchors for the setup, authentication, and orchestration "
        "discussions. The labeled blank area below is intentionally reserved "
        "for additional screenshots from an IDE or code editor."
    )
    report.image(
        ASSETS / "code-screenshots" / "01-app-bootstrap.jpg",
        max_height=150,
        caption="Figure 12. Flask application bootstrap, paths, and configuration.",
    )
    report.placeholder("Reserved coding screenshot area A", height=105)
    report.placeholder("Reserved coding screenshot area B", height=105)
    report.para(
        "Recommended additions: a close-up of event_normalizer.py, one "
        "detection rule with its threshold, and the risk-score breakdown. "
        "Use screenshots that omit secrets, real usernames, private IP "
        "addresses, or other sensitive evidence.",
        "body_small",
    )


def main():
    report = Report()
    draw_cover(report)
    page_2(report)
    page_3(report)
    page_4(report)
    page_5(report)
    page_6(report)
    page_7(report)
    page_8(report)
    page_9(report)
    page_10(report)
    page_11(report)
    page_12(report)
    page_13(report)
    page_14(report)
    page_15(report)
    page_16(report)
    page_17(report)
    page_18(report)
    page_19(report)
    page_20(report)
    page_21(report)
    page_22(report)
    page_23(report)
    page_24(report)
    page_25(report)
    page_26(report)
    report.close()
    print(f"Generated {OUTPUT}")


if __name__ == "__main__":
    main()
