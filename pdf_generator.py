from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Flowable,
    KeepTogether,
)

# Framework order and recommendation text, shared with the web report.
# Optional so this module still works if imported on its own.
try:
    from controls import frameworks as FRAMEWORKS
except ImportError:
    FRAMEWORKS = {}
try:
    from recommendations import recommendations as RECOMMENDATIONS
except ImportError:
    RECOMMENDATIONS = {}


# ---------------------------------------------------------------- palette

INK = HexColor("#0F1B2D")
TEXT = HexColor("#1C2733")
MUTED = HexColor("#5B6878")
HEADER_LIGHT = HexColor("#C5CEDA")
RULE = HexColor("#E2E6EB")
WHITE = HexColor("#FFFFFF")

GREEN = HexColor("#067A52")
GREEN_TINT = HexColor("#E3F2EC")
AMBER = HexColor("#A15C00")
AMBER_TINT = HexColor("#F8EEDF")
RED = HexColor("#C0262D")
RED_TINT = HexColor("#F9E6E7")

RISK_COLOURS = {
    "low": (GREEN, GREEN_TINT),
    "medium": (AMBER, AMBER_TINT),
    "high": (RED, RED_TINT),
}

# ---------------------------------------------------------------- page geometry

PAGE_W, PAGE_H = letter
MARGIN_X = 54
HEADER_H = 52
FOOTER_Y = 36
CONTENT_W = PAGE_W - 2 * MARGIN_X

# ---------------------------------------------------------------- text styles

TITLE = ParagraphStyle(
    "title", fontName="Helvetica-Bold", fontSize=20, leading=24,
    textColor=INK, spaceAfter=4,
)
SECTION = ParagraphStyle(
    "section", fontName="Helvetica-Bold", fontSize=11, leading=14,
    textColor=INK, spaceBefore=18, spaceAfter=8,
)
LABEL = ParagraphStyle(
    "label", fontName="Helvetica-Bold", fontSize=7, leading=9,
    textColor=MUTED,
)
VALUE = ParagraphStyle(
    "value", fontName="Helvetica", fontSize=10, leading=13, textColor=TEXT,
)
BODY = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9, leading=12, textColor=TEXT,
)
BODY_MUTED = ParagraphStyle("body_muted", parent=BODY, textColor=MUTED)
TH = ParagraphStyle(
    "th", fontName="Helvetica-Bold", fontSize=7, leading=9, textColor=MUTED,
)


def _p(text, style):
    """Paragraph with user text escaped so &, < and > render literally."""
    return Paragraph(escape(str(text)), style)


# ---------------------------------------------------------------- flowables

class Tag(Flowable):
    """Small square-cornered status tag: uppercase text on a tinted fill."""

    FONT = "Helvetica-Bold"
    SIZE = 7
    PAD_X = 5
    HEIGHT = 13

    def __init__(self, text, fg, bg):
        super().__init__()
        self.text = text.upper()
        self.fg = fg
        self.bg = bg
        self.width = stringWidth(self.text, self.FONT, self.SIZE) + 2 * self.PAD_X
        self.height = self.HEIGHT

    def wrap(self, avail_w, avail_h):
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.rect(0, 0, self.width, self.height, stroke=0, fill=1)
        c.setFillColor(self.fg)
        t = c.beginText(self.PAD_X, 4)
        t.setFont(self.FONT, self.SIZE)
        t.setCharSpace(0.4)
        t.textOut(self.text)
        t.setCharSpace(0)
        c.drawText(t)


class SegmentBar(Flowable):
    """One segment per control, green for in place and red for gaps."""

    BAR_H = 12
    GAP = 2
    LEGEND_H = 18

    def __init__(self, states, width):
        super().__init__()
        self.states = states
        self.width = width
        self.height = self.BAR_H + self.LEGEND_H

    def wrap(self, avail_w, avail_h):
        return self.width, self.height

    def draw(self):
        c = self.canv
        n = len(self.states)
        if n:
            seg_w = (self.width - self.GAP * (n - 1)) / n
            y = self.LEGEND_H
            for i, ok in enumerate(self.states):
                c.setFillColor(GREEN if ok else RED)
                c.rect(i * (seg_w + self.GAP), y, seg_w, self.BAR_H,
                       stroke=0, fill=1)

        # Legend
        x = 0
        for colour, label in ((GREEN, "In place"), (RED, "Gap")):
            c.setFillColor(colour)
            c.rect(x, 2, 7, 7, stroke=0, fill=1)
            c.setFillColor(MUTED)
            c.setFont("Helvetica", 8)
            c.drawString(x + 11, 2.5, label)
            x += 11 + stringWidth(label, "Helvetica", 8) + 16


# ---------------------------------------------------------------- page chrome

def _page_chrome(date):
    def draw(canv, doc):
        canv.saveState()

        # Header band
        canv.setFillColor(INK)
        canv.rect(0, PAGE_H - HEADER_H, PAGE_W, HEADER_H, stroke=0, fill=1)

        wordmark = canv.beginText(MARGIN_X, PAGE_H - HEADER_H / 2 - 4)
        wordmark.setFont("Courier-Bold", 12)
        wordmark.setCharSpace(3)
        wordmark.setFillColor(WHITE)
        wordmark.textOut("CYBERCOMPLY")
        wordmark.setCharSpace(0)  # char spacing persists on the canvas otherwise
        canv.drawText(wordmark)

        canv.setFillColor(HEADER_LIGHT)
        canv.setFont("Helvetica", 8.5)
        canv.drawRightString(PAGE_W - MARGIN_X, PAGE_H - HEADER_H / 2 + 3,
                             "Compliance assessment report")
        canv.setFont("Courier", 8.5)
        canv.drawRightString(PAGE_W - MARGIN_X, PAGE_H - HEADER_H / 2 - 9,
                             str(date))

        # Footer
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(MARGIN_X, FOOTER_Y + 12, PAGE_W - MARGIN_X, FOOTER_Y + 12)
        canv.setFillColor(MUTED)
        canv.setFont("Helvetica", 7.5)
        canv.drawString(MARGIN_X, FOOTER_Y,
                        "CyberComply · ISO 27001, NIST CSF, CIS Controls")
        canv.setFont("Courier", 7.5)
        canv.drawRightString(PAGE_W - MARGIN_X, FOOTER_Y,
                             f"Page {doc.page}")

        canv.restoreState()
    return draw


# ---------------------------------------------------------------- sections

def _section(number, title, count=None):
    text = f"{number}.&nbsp;&nbsp;{escape(title)}"
    if count is not None:
        text += f'&nbsp;&nbsp;<font name="Courier" color="#5B6878">{count}</font>'
    return Paragraph(text, SECTION)


def _engagement(organization, assessor, department, framework, date):
    def cell(label, value):
        return [_p(label.upper(), LABEL), Spacer(1, 3), _p(value, VALUE)]

    rows = [
        [cell("Organization", organization),
         cell("Assessor", assessor),
         cell("Department", department)],
        [cell("Framework", framework),
         cell("Date", date),
         ""],
    ]
    col = CONTENT_W / 3
    t = Table(rows, colWidths=[col] * 3)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, RULE),
    ]))
    return t


def _result(score, risk, completed, missing, states):
    fg, bg = RISK_COLOURS.get(str(risk).strip().lower(), (INK, RULE))
    total = len(states)

    score_style = ParagraphStyle(
        "score", fontName="Helvetica-Bold", fontSize=46, leading=48,
        textColor=fg,
    )
    figure = Paragraph(
        f'{escape(str(score))}<font size="20">%</font>', score_style
    )

    meta = Table(
        [
            [_p("RISK", LABEL), Tag(f"{risk}", fg, bg)],
            [_p("IN PLACE", LABEL),
             _p(f"{len(completed)} of {total} controls in place", BODY)],
            [_p("GAPS", LABEL), _p(str(len(missing)), BODY)],
        ],
        colWidths=[60, None],
    )
    meta.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))

    top = Table([[figure, meta]], colWidths=[150, CONTENT_W - 150])
    top.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("LINEAFTER", (0, 0), (0, 0), 0.5, RULE),
        ("LEFTPADDING", (1, 0), (1, 0), 18),
    ]))

    return [top, Spacer(1, 16), SegmentBar(states, CONTENT_W)]


def _ledger(header, rows, col_widths):
    t = Table([header] + rows, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, 0), 5),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
        ("LINEABOVE", (0, 0), (-1, 0), 0.5, RULE),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, RULE),
    ]))
    return t


# ---------------------------------------------------------------- entry point

def generate_pdf(
        filename,
        organization,
        assessor,
        department,
        date,
        framework,
        score,
        risk,
        completed,
        missing,
        recommendations
):

    completed = list(completed)
    missing = list(missing)
    recommendations = list(recommendations)

    # Segment order: the framework's own control order, as on the web report.
    # Falls back to completed-then-missing if the framework is unknown.
    order = [c for c in FRAMEWORKS.get(framework, [])
             if c in completed or c in missing]
    if len(order) != len(completed) + len(missing):
        order = completed + missing
    done = set(completed)
    states = [c in done for c in order]

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        # The frame adds 6pt padding per side; offset it so content aligns
        # with the header and footer at MARGIN_X.
        leftMargin=MARGIN_X - 6,
        rightMargin=MARGIN_X - 6,
        topMargin=HEADER_H + 40,
        bottomMargin=FOOTER_Y + 36,
        title=f"Compliance report: {framework}",
        author="CyberComply",
    )

    content = [
        _p(f"Compliance report: {framework}", TITLE),
        _p(date, BODY_MUTED),

        _section(1, "Engagement"),
        _engagement(organization, assessor, department, framework, date),
    ]

    content.append(KeepTogether(
        [_section(2, "Result")]
        + _result(score, risk, completed, missing, states)
    ))

    # Controls in place
    content.append(_section(3, "Controls in place", len(completed)))
    if completed:
        rows = [[_p(c, BODY), Tag("In place", GREEN, GREEN_TINT)]
                for c in completed]
        content.append(_ledger(
            [_p("CONTROL", TH), _p("STATUS", TH)],
            rows,
            [CONTENT_W - 90, 90],
        ))
    else:
        content.append(_p("No controls were marked as in place.", BODY_MUTED))

    # Gaps
    content.append(_section(4, "Gaps", len(missing)))
    if missing:
        rows = []
        for i, c in enumerate(missing):
            rec = RECOMMENDATIONS.get(c) or (
                recommendations[i] if i < len(recommendations) else ""
            )
            rows.append([_p(c, BODY), Tag("Gap", RED, RED_TINT),
                         _p(rec, BODY)])
        content.append(_ledger(
            [_p("CONTROL", TH), _p("STATUS", TH), _p("RECOMMENDATION", TH)],
            rows,
            [170, 60, CONTENT_W - 230],
        ))
    else:
        content.append(_p(
            "No gaps. All controls in this framework are in place.",
            BODY_MUTED,
        ))

    chrome = _page_chrome(date)
    doc.build(content, onFirstPage=chrome, onLaterPages=chrome)
