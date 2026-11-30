"""Shared PDF helpers. All documents carry a SYNTHETIC footer."""
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, Image, KeepTogether)
from reportlab.pdfgen import canvas as rl_canvas

W, H = A4
NAVY = colors.HexColor("#1F3A5F")
SHADE = colors.HexColor("#EEF1F6")
LINE = colors.HexColor("#B8C0CC")
RED = colors.HexColor("#9B1C1C")

_ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=_ss["Normal"], fontName="Helvetica", fontSize=9.5, leading=13.5, spaceAfter=4)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8, leading=10.5, textColor=colors.HexColor("#444444"))
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9, leading=12, spaceAfter=0)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")
CELLR = ParagraphStyle("cellr", parent=CELL, alignment=2)
H1 = ParagraphStyle("h1", parent=BODY, fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=NAVY, spaceAfter=6, spaceBefore=2)
H2 = ParagraphStyle("h2", parent=BODY, fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=NAVY, spaceBefore=8, spaceAfter=4)
CL = ParagraphStyle("clause", parent=BODY, leftIndent=26, firstLineIndent=-26)


def P(text, style=BODY):
    return Paragraph(escape(text).replace("\n", "<br/>"), style)


def PB(text, style=BODY):
    """Paragraph with simple <b> markup allowed (caller escapes content)."""
    return Paragraph(text, style)


def kv(rows, widths=(55 * mm, 119 * mm)):
    data = [[Paragraph(escape(k), CELLB), Paragraph(escape(v).replace("\n", "<br/>"), CELL)] for k, v in rows]
    t = Table(data, colWidths=widths)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("BACKGROUND", (0, 0), (0, -1), SHADE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def grid(header, rows, widths, right=()):
    def cell(v, i, bold=False):
        st = CELLR if i in right else (CELLB if bold else CELL)
        return Paragraph(escape(str(v)), st)
    data = [[Paragraph(escape(h), ParagraphStyle("hh", parent=CELLB, textColor=colors.white,
                                                  alignment=2 if i in right else 0)) for i, h in enumerate(header)]]
    for r in rows:
        data.append([cell(v, i) for i, v in enumerate(r)])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8F9FB")]),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def total_row(label, value, widths):
    t = Table([[Paragraph(escape(label), CELLB), Paragraph(escape(value), ParagraphStyle("tr", parent=CELLB, alignment=2))]],
              colWidths=widths)
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1, NAVY), ("BACKGROUND", (0, 0), (-1, -1), SHADE),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def stamp(text):
    t = Table([[Paragraph("<b>%s</b>" % escape(text), ParagraphStyle("st", parent=CELL, textColor=RED, alignment=1))]],
              colWidths=[60 * mm])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1.4, RED), ("TOPPADDING", (0, 0), (-1, -1), 4),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    t.hAlign = "RIGHT"
    return t


def money(n):
    return "{:,}".format(int(n))


def build_pdf(path, story, org, title, ref=""):
    class NumberedCanvas(rl_canvas.Canvas):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self._saved = []

        def showPage(self):
            self._saved.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            n = len(self._saved)
            for st in self._saved:
                self.__dict__.update(st)
                self._decorate(n)
                super().showPage()
            super().save()

        def _decorate(self, n):
            self.setFillColor(NAVY)
            self.setFont("Helvetica-Bold", 10)
            self.drawString(18 * mm, H - 14 * mm, org)
            self.setFont("Helvetica", 8.5)
            self.setFillColor(colors.HexColor("#555555"))
            self.drawRightString(W - 18 * mm, H - 14 * mm, title + ("  |  " + ref if ref else ""))
            self.setStrokeColor(NAVY)
            self.setLineWidth(1.2)
            self.line(18 * mm, H - 17 * mm, W - 18 * mm, H - 17 * mm)
            self.setStrokeColor(LINE)
            self.setLineWidth(0.5)
            self.line(18 * mm, 15 * mm, W - 18 * mm, 15 * mm)
            self.setFont("Helvetica-Oblique", 7.5)
            self.setFillColor(RED)
            self.drawString(18 * mm, 10.5 * mm, "SYNTHETIC DOCUMENT - generated for software testing only. Not a real policy, claim, person or business.")
            self.setFillColor(colors.HexColor("#555555"))
            self.setFont("Helvetica", 8)
            self.drawRightString(W - 18 * mm, 10.5 * mm, "Page %d of %d" % (self._pageNumber, n))

    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=24 * mm, bottomMargin=20 * mm, title=title, author=org)
    doc.build(story, canvasmaker=NumberedCanvas)
