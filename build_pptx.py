# -*- coding: utf-8 -*-
"""
Belmont Council on Aging — 2025 Needs Assessment
Professional 48-slide PowerPoint deck.

Data is pulled from belmont_common.py (the authoritative source that the three
HTML deliverables were generated from). Built entirely with python-pptx using
manually-composed shapes on BLANK layouts (no placeholder themes).
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import ChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

import belmont_common as C

D = C.DATA

# --------------------------------------------------------------------------- #
# COLOR PALETTE
# --------------------------------------------------------------------------- #
NAVY        = (26, 58, 107)
NAVY_MID    = (36, 80, 138)
TEAL        = (43, 122, 158)
TEAL_LIGHT  = (219, 238, 255)
GOLD        = (200, 153, 42)
GOLD_LIGHT  = (254, 243, 220)
CRIMSON     = (166, 50, 40)
CRIM_LIGHT  = (253, 232, 230)
PURPLE      = (107, 79, 168)
PURP_LIGHT  = (237, 233, 254)
GREEN       = (45, 122, 79)
GREEN_LIGHT = (212, 240, 225)
WHITE       = (255, 255, 255)
LIGHT_BG    = (245, 248, 252)
SLATE       = (100, 116, 139)
INK         = (30, 41, 59)
BORDER      = (221, 229, 239)
SOFT_BLUE   = (207, 224, 244)   # subtitle text on navy
FAINT_NAVY  = (74, 104, 156)    # decorative large numerals on navy
QUOTE_TINT  = (235, 240, 248)   # light navy tint for quote cards

TITLE_FONT = "Palatino Linotype"
BODY_FONT  = "Calibri"

SW, SH = 13.33, 7.5
TOTAL_SLIDES = 48

# --------------------------------------------------------------------------- #
# PRESENTATION SETUP
# --------------------------------------------------------------------------- #
prs = Presentation()
prs.slide_width  = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]


# --------------------------------------------------------------------------- #
# LOW-LEVEL HELPERS
# --------------------------------------------------------------------------- #
def _rgb(c):
    return RGBColor(*c)

def _no_line(shape):
    shape.line.fill.background()

def _line(shape, color, w=1.0):
    shape.line.color.rgb = _rgb(color)
    shape.line.width = Pt(w)

def _no_shadow(shape):
    try:
        shape.shadow.inherit = False
    except Exception:
        pass

def new_slide():
    return prs.slides.add_slide(BLANK)

def add_bg(slide, color=LIGHT_BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = _rgb(color)

def add_accent_bar(slide, color=NAVY, width_in=0.12):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0),
                                 Inches(width_in), Inches(SH))
    bar.fill.solid(); bar.fill.fore_color.rgb = _rgb(color)
    _no_line(bar); _no_shadow(bar)
    return bar

def add_rect(slide, x, y, w, h, color, line_color=None, line_w=1.0, shape=MSO_SHAPE.RECTANGLE):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.fill.solid(); sp.fill.fore_color.rgb = _rgb(color)
    if line_color is None:
        _no_line(sp)
    else:
        _line(sp, line_color, line_w)
    _no_shadow(sp)
    return sp

def add_rounded_rect(slide, x, y, w, h, color, line_color=None, line_w=1.0, radius=0.08):
    sp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                Inches(w), Inches(h))
    sp.fill.solid(); sp.fill.fore_color.rgb = _rgb(color)
    if line_color is None:
        _no_line(sp)
    else:
        _line(sp, line_color, line_w)
    _no_shadow(sp)
    try:
        sp.adjustments[0] = radius
    except Exception:
        pass
    return sp

def _style_run(run, size, color, bold, italic, font):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font
    run.font.color.rgb = _rgb(color)

def add_text_box(slide, text, x, y, w, h, font=BODY_FONT, size=13, color=INK,
                 bold=False, italic=False, wrap=True, align=PP_ALIGN.LEFT,
                 line_spacing=None, space_after=4, anchor=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    if anchor is not None:
        tf.vertical_anchor = anchor
    for i, line in enumerate(str(text).split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_before = Pt(0)
        p.space_after = Pt(space_after)
        if line_spacing:
            p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        _style_run(run, size, color, bold, italic, font)
    return tb

def add_rich_box(slide, segments, x, y, w, h, align=PP_ALIGN.LEFT, anchor=None,
                 line_spacing=None, space_after=4):
    """segments: list of paragraphs; each paragraph is list of (text, opts) runs.
    opts keys: size,color,bold,italic,font."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    if anchor is not None:
        tf.vertical_anchor = anchor
    for i, para in enumerate(segments):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_before = Pt(0)
        p.space_after = Pt(space_after)
        if line_spacing:
            p.line_spacing = line_spacing
        for seg_text, opts in para:
            run = p.add_run()
            run.text = seg_text
            _style_run(run, opts.get("size", 13), opts.get("color", INK),
                       opts.get("bold", False), opts.get("italic", False),
                       opts.get("font", BODY_FONT))
    return tb

def add_bullets(slide, items, x, y, w, h, size=12, color=INK, font=BODY_FONT,
                bullet="•", bullet_color=None, space_after=6, line_spacing=1.05, bold=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    bc = bullet_color or color
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(0)
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        if bullet:
            r1 = p.add_run(); r1.text = bullet + "  "
            _style_run(r1, size, bc, True, False, font)
        r2 = p.add_run(); r2.text = item
        _style_run(r2, size, color, bold, False, font)
    return tb

def add_section_label(slide, text, color=NAVY, x=0.55, y=0.22):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(11.0), Inches(0.25))
    tf = tb.text_frame; tf.word_wrap = False
    tf.margin_left = Pt(0); tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    p = tf.paragraphs[0]; p.space_before = Pt(0); p.space_after = Pt(0)
    run = p.add_run()
    run.text = " ".join(list(text.upper())).replace("   ", "  ")  # subtle letter-spacing
    # restore single spaces between words but keep tracking; simpler: just uppercase
    run.text = text.upper()
    _style_run(run, 9, color, True, False, BODY_FONT)
    return tb

def add_title(slide, text, color=NAVY, size=28, bold=True, x=0.55, y=0.46, w=12.3, h=0.95):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = Pt(0); tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    p = tf.paragraphs[0]; p.space_before = Pt(0); p.space_after = Pt(0)
    p.line_spacing = 1.0
    run = p.add_run(); run.text = text
    _style_run(run, size, color, bold, False, TITLE_FONT)
    return tb

def add_slide_number(slide, num, total=TOTAL_SLIDES):
    tb = slide.shapes.add_textbox(Inches(SW - 1.9), Inches(SH - 0.42), Inches(1.7), Inches(0.3))
    tf = tb.text_frame; tf.word_wrap = False
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    p.space_before = Pt(0); p.space_after = Pt(0)
    run = p.add_run(); run.text = f"Slide {num} of {total}"
    _style_run(run, 9, SLATE, False, False, BODY_FONT)
    return tb

def add_divider(slide, y_in, x0=0.55, x1=SW - 0.55, color=BORDER, w=1.0):
    ln = slide.shapes.add_connector(2, Inches(x0), Inches(y_in), Inches(x1), Inches(y_in))
    ln.line.color.rgb = _rgb(color); ln.line.width = Pt(w)
    return ln

def add_stat_box(slide, number, label, x, y, w, h, num_color=NAVY, bg_color=WHITE,
                 accent_color=NAVY, num_size=40, label_size=11, border=BORDER):
    card = add_rounded_rect(slide, x, y, w, h, bg_color, line_color=border, line_w=1.0, radius=0.10)
    # left accent bar
    add_rect(slide, x, y + 0.07, 0.09, h - 0.14, accent_color)
    # number
    add_text_box(slide, str(number), x + 0.22, y + 0.06, w - 0.34, h * 0.55,
                 font=TITLE_FONT, size=num_size, color=num_color, bold=True,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.BOTTOM, space_after=0)
    # label
    add_text_box(slide, label, x + 0.24, y + h * 0.55, w - 0.40, h * 0.42,
                 font=BODY_FONT, size=label_size, color=SLATE, bold=False,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=0, line_spacing=0.98)
    return card

def add_progress_bar(slide, label, value_pct, x, y, w, bar_height=0.22,
                     fill_color=TEAL, track_color=BORDER, label_size=11,
                     label_color=INK, value_color=None, bold_label=False, max_pct=100):
    """Label row above a track; value % shown at right of the label row."""
    value_color = value_color or fill_color
    # label
    add_text_box(slide, label, x, y, w * 0.74, 0.24, size=label_size, color=label_color,
                 bold=bold_label, align=PP_ALIGN.LEFT, space_after=0)
    add_text_box(slide, f"{value_pct}%", x + w * 0.74, y, w * 0.26, 0.24, size=label_size,
                 color=value_color, bold=True, align=PP_ALIGN.RIGHT, space_after=0)
    ty = y + 0.26
    add_rounded_rect(slide, x, ty, w, bar_height, track_color, radius=0.5)
    fw = max(0.04, w * min(value_pct, max_pct) / max_pct)
    add_rounded_rect(slide, x, ty, fw, bar_height, fill_color, radius=0.5)
    return ty + bar_height

INSIGHT_STYLES = {
    "teal":   (TEAL_LIGHT, TEAL,   (16, 89, 122)),
    "gold":   (GOLD_LIGHT, GOLD,   (122, 86, 15)),
    "warn":   (CRIM_LIGHT, CRIMSON,(124, 29, 21)),
    "green":  (GREEN_LIGHT, GREEN, (28, 87, 56)),
    "purple": (PURP_LIGHT, PURPLE, (76, 53, 127)),
    "navy":   ((237, 242, 249), NAVY, NAVY),
}

def add_insight_box(slide, text, x, y, w, h, style="teal", size=12.5, bold_lead=None,
                    title=None):
    bg, accent, txt_color = INSIGHT_STYLES.get(style, INSIGHT_STYLES["teal"])
    add_rounded_rect(slide, x, y, w, h, bg, radius=0.10)
    add_rect(slide, x, y + 0.06, 0.10, h - 0.12, accent)
    tb = slide.shapes.add_textbox(Inches(x + 0.26), Inches(y + 0.06), Inches(w - 0.42), Inches(h - 0.12))
    tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Pt(2); tf.margin_right = Pt(2); tf.margin_top = Pt(2); tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]; p.space_before = Pt(0); p.space_after = Pt(0); p.line_spacing = 1.04
    if title:
        rt = p.add_run(); rt.text = title + "  "
        _style_run(rt, size, txt_color, True, False, BODY_FONT)
    run = p.add_run(); run.text = text
    _style_run(run, size, txt_color, False, False, BODY_FONT)
    return tb

def add_quote_box(slide, quote_text, attribution, x, y, w, h, bg_color=TEAL_LIGHT,
                  accent_color=TEAL, quote_size=13, quote_color=INK):
    add_rounded_rect(slide, x, y, w, h, bg_color, radius=0.06)
    add_rect(slide, x, y + 0.05, 0.09, h - 0.10, accent_color)
    # big quotation mark
    add_text_box(slide, "“", x + 0.16, y - 0.02, 0.6, 0.6, font=TITLE_FONT,
                 size=40, color=accent_color, bold=True, space_after=0)
    tb = slide.shapes.add_textbox(Inches(x + 0.30), Inches(y + 0.12), Inches(w - 0.55), Inches(h - 0.20))
    tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Pt(2); tf.margin_right = Pt(2); tf.margin_top = Pt(2); tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]; p.space_before = Pt(0); p.space_after = Pt(6); p.line_spacing = 1.08
    r = p.add_run(); r.text = quote_text
    _style_run(r, quote_size, quote_color, False, True, TITLE_FONT)
    pa = tf.add_paragraph(); pa.space_before = Pt(2); pa.space_after = Pt(0)
    ra = pa.add_run(); ra.text = attribution
    _style_run(ra, 10, accent_color, True, False, BODY_FONT)
    return tb


# --------------------------------------------------------------------------- #
# NATIVE CHART HELPER
# --------------------------------------------------------------------------- #
def add_chart(slide, chart_type, categories, series, x, y, w, h, colors,
              title=None, data_labels=False, legend=True, percent=True,
              reverse_h=True, gap_width=60, overlap=None, max_scale=None,
              cat_font=9, hide_value_axis=False, label_size=9):
    """
    series: list of (name, values) tuples in stack/cluster order.
    colors: list of RGB tuples aligned to series order.
    For horizontal BAR_* types, categories+values are reversed so the first
    listed category appears at the TOP (PowerPoint plots first at bottom).
    """
    is_horizontal = chart_type in (XL_CHART_TYPE.BAR_CLUSTERED,
                                   XL_CHART_TYPE.BAR_STACKED,
                                   XL_CHART_TYPE.BAR_STACKED_100)
    cats = list(categories)
    ser = [(n, list(v)) for n, v in series]
    if is_horizontal and reverse_h:
        cats = cats[::-1]
        ser = [(n, v[::-1]) for n, v in ser]

    cd = ChartData()
    cd.categories = cats
    for name, vals in ser:
        cd.add_series(name, vals)

    gframe = slide.shapes.add_chart(chart_type, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    chart = gframe.chart
    chart.font.name = BODY_FONT
    chart.font.size = Pt(cat_font)
    try:
        chart.chart_style = 10
    except Exception:
        pass

    # title
    if title:
        chart.has_title = True
        chart.chart_title.text_frame.text = title
        tp = chart.chart_title.text_frame.paragraphs[0]
        tp.font.name = TITLE_FONT; tp.font.size = Pt(12); tp.font.bold = True
        tp.font.color.rgb = _rgb(NAVY)
    else:
        chart.has_title = False

    # legend
    if legend and len(ser) > 1:
        chart.has_legend = True
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
        chart.legend.include_in_layout = False
        chart.legend.font.size = Pt(9)
        chart.legend.font.name = BODY_FONT
    else:
        chart.has_legend = False

    # series colors
    for i, s in enumerate(chart.series):
        s.format.fill.solid()
        s.format.fill.fore_color.rgb = _rgb(colors[i % len(colors)])
        s.format.line.fill.background()

    plot = chart.plots[0]
    try:
        plot.gap_width = gap_width
    except Exception:
        pass
    if overlap is not None:
        try:
            plot.overlap = overlap
        except Exception:
            pass

    # data labels
    if data_labels:
        plot.has_data_labels = True
        dl = plot.data_labels
        dl.number_format = '0"%"' if percent else 'General'
        dl.number_format_is_linked = False
        dl.font.size = Pt(label_size); dl.font.name = BODY_FONT
        dl.font.bold = True
        dl.font.color.rgb = _rgb(INK)
        try:
            if chart_type in (XL_CHART_TYPE.BAR_CLUSTERED,):
                dl.position = XL_LABEL_POSITION.OUTSIDE_END
            elif chart_type in (XL_CHART_TYPE.COLUMN_CLUSTERED,):
                dl.position = XL_LABEL_POSITION.OUTSIDE_END
        except Exception:
            pass

    # axes styling
    try:
        cax = chart.category_axis
        cax.tick_labels.font.size = Pt(cat_font)
        cax.tick_labels.font.name = BODY_FONT
        cax.format.line.color.rgb = _rgb(BORDER)
        cax.has_major_gridlines = False
    except Exception:
        pass
    try:
        vax = chart.value_axis
        vax.tick_labels.font.size = Pt(8)
        vax.tick_labels.font.name = BODY_FONT
        if percent:
            vax.tick_labels.number_format = '0"%"'
            vax.tick_labels.number_format_is_linked = False
        vax.has_major_gridlines = True
        vax.major_gridlines.format.line.color.rgb = _rgb(BORDER)
        vax.major_gridlines.format.line.width = Pt(0.5)
        vax.format.line.fill.background()
        if max_scale is not None:
            vax.maximum_scale = max_scale
            vax.minimum_scale = 0
        if hide_value_axis:
            vax.visible = False
    except Exception:
        pass

    # remove chart borders
    try:
        chart.plot_area.format.line.fill.background()
    except Exception:
        pass
    try:
        chart.chart_area.format.line.fill.background()
        chart.chart_area.format.fill.background()
    except Exception:
        pass
    return chart


# --------------------------------------------------------------------------- #
# STANDARD SLIDE SCAFFOLD
# --------------------------------------------------------------------------- #
def base_slide(section_label, title, accent=NAVY, title_size=28, num=None):
    s = new_slide()
    add_bg(s, LIGHT_BG)
    add_accent_bar(s, accent)
    if section_label:
        add_section_label(s, section_label, accent)
    if title:
        add_title(s, title, NAVY, title_size)
    if num:
        add_slide_number(s, num)
    return s

def section_divider(num_text, title, subtitle, bg=NAVY, sub_color=SOFT_BLUE, num=None):
    s = new_slide()
    add_bg(s, bg)
    # giant faint section number
    add_text_box(s, num_text, 0.5, 0.35, 6.0, 2.2, font=TITLE_FONT, size=120,
                 color=FAINT_NAVY, bold=True, space_after=0)
    # title
    add_text_box(s, title, 0.7, 3.05, 12.0, 1.8, font=TITLE_FONT, size=42,
                 color=WHITE, bold=True, space_after=0, line_spacing=1.0)
    # subtitle
    add_text_box(s, subtitle, 0.72, 4.55, 11.5, 1.0, font=BODY_FONT, size=16,
                 color=sub_color, bold=False, space_after=0, line_spacing=1.1)
    # gold bottom bar
    add_rect(s, 0, SH - 0.08, SW, 0.08, GOLD)
    if num:
        add_slide_number(s, num)
    return s


# =========================================================================== #
# SLIDE BUILDERS
# =========================================================================== #
def slide_01_title():
    s = new_slide()
    add_bg(s, NAVY)
    # decorative diagonal band
    deco = add_rect(s, 7.0, -1.5, 9.0, 6.0, NAVY_MID)
    deco.rotation = 14
    deco2 = add_rect(s, 9.5, -2.0, 4.0, 6.0, TEAL)
    deco2.rotation = 14
    # bottom white band (40%)
    band_y = SH * 0.60
    add_rect(s, 0, band_y, SW, SH - band_y, WHITE)
    # eyebrow
    add_text_box(s, "TOWN OF BELMONT  ·  COUNCIL ON AGING & BEECH STREET CENTER",
                 0.7, 0.55, 11.5, 0.35, font=BODY_FONT, size=10, color=GOLD, bold=True)
    # main title
    add_text_box(s, "Belmont Council on Aging:\nPlanning for the Future",
                 0.7, 1.5, 9.6, 2.2, font=TITLE_FONT, size=44, color=WHITE, bold=True,
                 line_spacing=1.02, space_after=0)
    # subtitle
    add_text_box(s, "2025 Older Residents Needs Assessment — Key Findings & Recommendations",
                 0.72, 3.7, 9.4, 0.8, font=BODY_FONT, size=18, color=SOFT_BLUE, space_after=0)
    # decorative B circle badge
    circ = add_rect(s, 10.55, 1.95, 1.5, 1.5, NAVY, shape=MSO_SHAPE.OVAL)
    _line(circ, GOLD, 4.0)
    add_text_box(s, "B", 10.55, 2.02, 1.5, 1.36, font=TITLE_FONT, size=52, color=GOLD,
                 bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    # bottom band content — left
    add_text_box(s, "Produced by the Center for Social & Demographic Research on Aging",
                 0.7, band_y + 0.55, 8.2, 0.4, font=BODY_FONT, size=12, color=SLATE, bold=True)
    add_text_box(s, "UMass Boston Gerontology Institute  ·  October 2025",
                 0.7, band_y + 0.95, 8.2, 0.4, font=BODY_FONT, size=11, color=SLATE)
    add_text_box(s, "Coyle, C., Mazonson, N., & Somerville, C. (2025).",
                 0.7, band_y + 1.45, 8.2, 0.35, font=BODY_FONT, size=10, color=SLATE, italic=True)
    # right badge
    badge = add_rounded_rect(s, 9.6, band_y + 0.62, 3.1, 0.78, NAVY, radius=0.18)
    add_text_box(s, "N = 1,944 residents · 30% response rate", 9.6, band_y + 0.62, 3.1, 0.78,
                 font=BODY_FONT, size=12, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, space_after=0, line_spacing=1.0)
    print("Slide 1: Title — OK")

def slide_02_about():
    s = base_slide("ABOUT THIS REPORT",
                   "A Comprehensive Look at How Belmont's Older Residents Live, Age, and Thrive",
                   NAVY, title_size=24, num=2)
    body = ("This needs assessment was commissioned by the Town of Belmont and conducted by the "
            "Center for Social and Demographic Research on Aging at UMass Boston. It draws on a "
            "community survey of 1,944 residents age 60+, demographic analysis from the U.S. Census "
            "and UMass Donahue Institute projections, key informant interviews with five municipal "
            "leaders, and three focus groups with 25 total participants.")
    add_text_box(s, body, 0.6, 1.6, 6.2, 1.9, size=13, color=INK, line_spacing=1.15, space_after=6)
    add_text_box(s, "METHODOLOGY", 0.6, 3.55, 6.0, 0.3, size=11, color=NAVY, bold=True)
    add_bullets(s, [
        "Community Survey: 1,944 responses, 30% return rate, April–May 2025",
        "Focus Groups: 3 groups, 25 total participants — residents and senior-facing professionals",
        "Key Informant Interviews: 5 municipal leaders and department heads",
        "Demographic Data: U.S. Census ACS 2019–2023 and Donahue Institute projections",
    ], 0.6, 3.9, 6.4, 3.0, size=12, color=SLATE, bullet="▸", bullet_color=TEAL, space_after=9)
    # right 2x2 stat grid
    gx, gy, cw, ch, gap = 7.15, 1.6, 2.85, 1.55, 0.3
    add_stat_box(s, "1,944", "Residents Responded", gx, gy, cw, ch, num_color=TEAL, accent_color=TEAL, num_size=34)
    add_stat_box(s, "30%", "Response Rate", gx + cw + gap, gy, cw, ch, num_color=GREEN, accent_color=GREEN, num_size=34)
    add_stat_box(s, "1,944", "Age 60+ Surveyed", gx, gy + ch + gap, cw, ch, num_color=NAVY, accent_color=NAVY, num_size=34)
    add_stat_box(s, "Oct 2025", "Report Date", gx + cw + gap, gy + ch + gap, cw, ch, num_color=GOLD, accent_color=GOLD, num_size=28)
    print("Slide 2: About This Report — OK")

def slide_03_toc():
    s = base_slide("PRESENTATION OVERVIEW", "What We Cover Today", NAVY, title_size=28, num=3)
    cards = [
        ("01 · Who Belmont's Older Residents Are", "Demographics & community profile", NAVY, WHITE),
        ("02 · Financial Security & Housing", "Costs, burdens, and housing barriers", CRIMSON, WHITE),
        ("03 · Transportation & Walkability", "Mobility, sidewalks, and getting around", TEAL, WHITE),
        ("04 · Health, Disability & Caregiving", "Physical conditions and care burden", PURPLE, WHITE),
        ("05 · The Beech Street Center", "Engagement, barriers, and programs", GREEN, WHITE),
        ("06 · Inclusion & Social Connection", "Belonging and civic voice", SLATE, WHITE),
        ("07 · What Residents Are Saying", "Direct voices from the survey", GOLD, INK),
        ("08 · Recommendations & Action Plan", "Six evidence-based priorities", NAVY, WHITE),
    ]
    cw, ch, gx, gy, hgap, vgap = 5.95, 0.74, 0.6, 1.55, 0.35, 0.28
    for i, (title, sub, bg, fg) in enumerate(cards):
        col = i % 2
        row = i // 2
        x = gx + col * (cw + hgap)
        y = gy + row * (ch + vgap)
        add_rounded_rect(s, x, y, cw, ch, bg, radius=0.12)
        add_text_box(s, title, x + 0.25, y + 0.08, cw - 0.45, 0.36, font=TITLE_FONT, size=13,
                     color=fg, bold=True, space_after=0)
        add_text_box(s, sub, x + 0.25, y + 0.42, cw - 0.45, 0.28, font=BODY_FONT, size=10,
                     color=fg if bg != GOLD else INK, space_after=0)
    print("Slide 3: Table of Contents — OK")

# ---- SECTION 1: DEMOGRAPHICS ---------------------------------------------- #
def slide_04_divider():
    section_divider("01", "Who Belmont's Older Residents Are",
                    "Demographics, population growth, and the profile of the community",
                    bg=NAVY, num=4)
    print("Slide 4: Section 01 Divider — OK")

def slide_05_population():
    s = base_slide("DEMOGRAPHICS · SECTION 01", "Belmont's Older Population Today", NAVY, 28, num=5)
    # Left: 5 stacked stat boxes
    stats = [
        ("25%", "of Belmont residents are age 60+", TEAL),
        ("6,229", "residents age 60+ in 2020", NAVY),
        ("86%", "own their home", GREEN),
        ("24%", "of residents 65+ live alone", CRIMSON),
        ("63%", "of those 65+ hold a bachelor's or graduate degree", PURPLE),
    ]
    x, y, w, h, gap = 0.6, 1.5, 4.2, 0.92, 0.18
    for n, l, c in stats:
        add_stat_box(s, n, l, x, y, w, h, num_color=c, accent_color=c, num_size=30, label_size=11)
        y += h + gap
    # Middle/right: population growth column chart + projection callout
    add_chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED,
              ["2010", "2020", "2030*", "2035*"],
              [("Residents age 60+", [5308, 6229, 6999, 7250])],
              5.2, 1.5, 7.5, 3.7, [NAVY],
              title="Belmont Residents Age 60+ (Actual & Projected)",
              data_labels=True, legend=False, percent=False, gap_width=55)
    add_insight_box(s, "Belmont's older-adult population is projected to grow 37% between 2010 and "
                       "2035 — from 5,308 to over 7,250 residents. *2030 and 2035 are Donahue Institute projections.",
                    5.2, 5.45, 7.5, 1.0, style="green", size=12.5,
                    title="The window to act is now.")
    print("Slide 5: Population Profile — OK")

def slide_06_housing():
    s = base_slide("DEMOGRAPHICS · SECTION 01", "How Older Residents Live in Belmont", NAVY, 28, num=6)
    # Left: stacked horizontal tenure chart
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
              [("Own", [87, 87, 84, 86]), ("Rent", [11, 11, 13, 12]), ("Other", [2, 2, 3, 2])],
              0.6, 1.55, 6.6, 4.5, [TEAL, GOLD, SLATE],
              title="Housing Tenure by Age Group (%)", legend=True, percent=True)
    # Right: stat boxes + insight
    rx, rw = 7.5, 5.2
    add_stat_box(s, "86%", "own their homes", rx, 1.55, rw, 0.95, num_color=TEAL, accent_color=TEAL, num_size=30)
    add_stat_box(s, "24%", "live alone (age 65+)", rx, 2.65, rw, 0.95, num_color=CRIMSON, accent_color=CRIMSON, num_size=30)
    add_stat_box(s, "3%", "live in group quarters", rx, 3.75, rw, 0.95, num_color=SLATE, accent_color=SLATE, num_size=30)
    add_insight_box(s, "37% of older homeowners and 52% of older renters spend more than 30% of "
                       "their income on housing costs — a serious financial vulnerability.",
                    rx, 4.9, rw, 1.3, style="warn", size=12.5)
    print("Slide 6: Housing & Living Arrangements — OK")

def slide_07_employment():
    s = base_slide("DEMOGRAPHICS · SECTION 01", "Still Working, Fixed Incomes, Financial Vulnerability",
                   NAVY, 26, num=7)
    # Left: grouped column employment chart
    add_chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED,
              ["Age 60–69", "Age 70–79", "Age 80+"],
              [("Full-time", [41, 11, 3]), ("Part-time", [22, 17, 6]), ("Retired", [32, 72, 91])],
              0.6, 1.55, 6.5, 3.5, [TEAL, GOLD, NAVY],
              title="Employment Status by Age (%)", legend=True, percent=True, gap_width=40)
    add_insight_box(s, "41% of respondents in their 60s still work full-time — a critical reason "
                       "why evening and weekend BSC programming matters.",
                    0.6, 5.25, 6.5, 1.0, style="teal", size=12.5)
    # Right: income vulnerability
    rx, rw = 7.45, 5.25
    add_text_box(s, "$47,083", rx, 1.5, rw, 0.7, font=TITLE_FONT, size=40, color=CRIMSON, bold=True, space_after=0)
    add_text_box(s, "median income for older women living alone", rx, 2.18, rw, 0.35, size=12, color=INK, bold=True)
    add_text_box(s, "vs. $103,676 for older men living alone and $118,318 for all 65+ householders",
                 rx, 2.5, rw, 0.5, size=11, color=SLATE, italic=True)
    yy = 3.15
    add_text_box(s, "INCOME DISTRIBUTION, HOUSEHOLDERS 65+", rx, yy, rw, 0.25, size=10, color=NAVY, bold=True)
    yy += 0.34
    yy = add_progress_bar(s, "Under $50,000", 24, rx, yy, rw, fill_color=CRIMSON) + 0.12
    yy = add_progress_bar(s, "$50,000 – $99,999", 18, rx, yy, rw, fill_color=GOLD) + 0.12
    yy = add_progress_bar(s, "$100,000 or more", 58, rx, yy, rw, fill_color=GREEN) + 0.12
    add_insight_box(s, "24% of households headed by someone age 65+ report annual incomes under "
                       "$50,000 — compared to just 9% of those aged 45–64.",
                    rx, yy + 0.05, rw, 1.0, style="gold", size=12)
    print("Slide 7: Employment & Income — OK")

# ---- SECTION 2: FINANCIAL SECURITY & HOUSING ------------------------------ #
def slide_08_divider():
    section_divider("02", "Financial Security & Housing",
                    "The costs, burdens, and housing barriers that shape aging in place",
                    bg=CRIMSON, num=8)
    print("Slide 8: Section 02 Divider — OK")

def slide_09_afford():
    s = base_slide("FINANCIAL SECURITY · SECTION 02", "Home Costs Are the #1 Financial Pressure",
                   CRIMSON, 28, num=9)
    cats = ["Home maintenance", "Real estate taxes", "Car repairs / maintenance",
            "Utility bills", "Food", "Medical needs", "Rent or mortgage"]
    vals = [55, 35, 30, 22, 15, 13, 13]
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED, cats, [("Share", vals)],
              0.6, 1.5, 12.1, 4.0, [CRIMSON],
              title="% of Residents with Financial Difficulty Who Could Not Afford Each Item",
              data_labels=True, legend=False, percent=True, hide_value_axis=True, gap_width=55)
    add_text_box(s, "Among 19% of all respondents (n=372) who reported financial difficulty in the past 12 months.",
                 0.6, 5.55, 8.0, 0.3, size=10, color=SLATE, italic=True)
    add_stat_box(s, "19%", "of all respondents experienced financial difficulty",
                 7.0, 5.95, 2.8, 1.05, num_color=CRIMSON, accent_color=CRIMSON, num_size=30, label_size=10)
    add_stat_box(s, "$47,083", "median income, older women living alone",
                 9.95, 5.95, 2.75, 1.05, num_color=NAVY, accent_color=NAVY, num_size=26, label_size=10)
    print("Slide 9: What Residents Can't Afford — OK")

def slide_10_mods_repairs():
    s = base_slide("FINANCIAL SECURITY · SECTION 02", "Half of Residents Need Home Work — Many Can't Afford It",
                   CRIMSON, 25, num=10)
    # Left panel — modifications
    lx, lw = 0.6, 5.9
    add_rounded_rect(s, lx, 1.5, lw, 0.5, WHITE, line_color=BORDER)
    add_text_box(s, "Home Modifications (grab bars, railings)", lx + 0.2, 1.55, lw - 0.4, 0.4,
                 size=14, color=CRIMSON, bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy = 2.2
    yy = add_progress_bar(s, "Does not need modifications", 55, lx, yy, lw, fill_color=SLATE) + 0.14
    yy = add_progress_bar(s, "Needs & CAN afford", 33, lx, yy, lw, fill_color=GREEN) + 0.14
    yy = add_progress_bar(s, "Needs but CANNOT afford", 8, lx, yy, lw, fill_color=CRIMSON, bold_label=True, value_color=CRIMSON) + 0.14
    yy = add_progress_bar(s, "Not responsible (renter)", 4, lx, yy, lw, fill_color=GOLD) + 0.16
    add_insight_box(s, "18% who need modifications cannot afford them", lx, yy, lw, 0.72, style="warn",
                    size=12.5, title="⚠")
    # Right panel — repairs
    rx, rw = 6.8, 5.9
    add_rounded_rect(s, rx, 1.5, rw, 0.5, WHITE, line_color=BORDER)
    add_text_box(s, "Home Repairs (roof, HVAC, electrical)", rx + 0.2, 1.55, rw - 0.4, 0.4,
                 size=14, color=CRIMSON, bold=True, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    yy = 2.2
    yy = add_progress_bar(s, "Does not need repairs", 52, rx, yy, rw, fill_color=SLATE) + 0.14
    yy = add_progress_bar(s, "Needs & CAN afford", 28, rx, yy, rw, fill_color=GREEN) + 0.14
    yy = add_progress_bar(s, "Needs but CANNOT afford", 14, rx, yy, rw, fill_color=CRIMSON, bold_label=True, value_color=CRIMSON) + 0.14
    yy = add_progress_bar(s, "Not responsible (renter)", 6, rx, yy, rw, fill_color=GOLD) + 0.16
    add_insight_box(s, "28% who need repairs cannot afford them — double the rate for modifications",
                    rx, yy, rw, 0.72, style="warn", size=12.5, title="⚠")
    # bottom strip
    add_insight_box(s, "Together, these findings suggest hundreds of Belmont seniors are living in homes "
                       "that may no longer be safe — but cannot access the financial resources to fix them.",
                    0.6, 6.55, 12.1, 0.7, style="warn", size=12.5)
    print("Slide 10: Home Modifications & Repairs — OK")

def slide_11_future_housing():
    s = base_slide("FINANCIAL SECURITY · SECTION 02", "Where Residents Want to Go If They Have to Move",
                   CRIMSON, 27, num=11)
    cats = ["Smaller single-family home", "Apartment/condo/townhome", "Senior independent living",
            "Assisted living/CCRC", "ADU", "Multigenerational home", "Multi-family home",
            "Affordable housing", "Cohousing"]
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED, cats,
              [("Age 60–69", [50, 42, 24, 7, 9, 9, 11, 7, 7]),
               ("Age 70–79", [32, 35, 29, 19, 10, 9, 8, 7, 4]),
               ("Age 80+",   [16, 21, 29, 30, 7, 9, 4, 10, 2])],
              0.6, 1.5, 12.1, 4.55, [TEAL, GOLD, CRIMSON],
              title="Preferred Housing Type if Needed to Move (% by age group)",
              legend=True, percent=True, gap_width=40)
    add_insight_box(s, "Respondents age 80+ strongly prefer assisted living/CCRC (30%) and senior "
                       "independent living (29%) — contrasting sharply with those in their 60s, half of "
                       "whom prefer a smaller single-family home.",
                    0.6, 6.2, 12.1, 0.95, style="teal", size=12.5)
    print("Slide 11: Future Housing Preferences — OK")

def slide_12_voice_financial():
    s = base_slide("FINANCIAL SECURITY · SECTION 02", "In Their Own Words: The Cost of Staying in Belmont",
                   CRIMSON, 27, num=12)
    add_quote_box(s,
        "My property taxes on my modest, but perfect home, are now my highest expense, by far, "
        "compared to all other expenses. I will retire in the next few months, and these taxes will "
        "be very difficult to afford on my fixed income. I have friends who have been forced to leave Belmont.",
        "— Belmont Resident, 2025 COA Survey",
        0.6, 1.5, 12.1, 1.75, bg_color=CRIM_LIGHT, accent_color=CRIMSON, quote_size=13)
    add_quote_box(s,
        "Many senior citizens are retired and living on fixed incomes. Every time Belmont raises its "
        "taxes, it puts added stress on our ability to survive in Belmont. One must choose between "
        "paying for medicines or even food and paying the increased tax burden.",
        "— Belmont Resident, 2025 COA Survey",
        0.6, 3.45, 5.95, 1.95, bg_color=CRIM_LIGHT, accent_color=CRIMSON, quote_size=12.5)
    add_quote_box(s,
        "We are quite independent and able to take care of our needs, but as we get older we need a "
        "home more adapted to physical limitations. Our current home can't be adapted and we're very "
        "concerned there isn't housing for us in Belmont we can afford.",
        "— Belmont Resident, 2025 COA Survey",
        6.75, 3.45, 5.95, 1.95, bg_color=CRIM_LIGHT, accent_color=CRIMSON, quote_size=12.5)
    print("Slide 12: Resident Voice — Financial — OK")

# ---- SECTION 3: TRANSPORTATION -------------------------------------------- #
def slide_13_divider():
    section_divider("03", "Transportation & Walkability",
                    "How residents get around — and the mobility barriers that grow with age",
                    bg=TEAL, num=13)
    print("Slide 13: Section 03 Divider — OK")

def slide_14_driving():
    s = base_slide("TRANSPORTATION · SECTION 03", "Driving Limitations Grow Sharply with Age",
                   TEAL, 28, num=14)
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
              [("Drives, no limitations", [85, 72, 45, 71]),
               ("Drives with some limitations", [11, 22, 32, 20]),
               ("Does not drive", [4, 6, 23, 9])],
              0.6, 1.55, 7.4, 4.6, [GREEN, GOLD, CRIMSON],
              title="Driving Status by Age Group (%)", legend=True, percent=True)
    rx, rw = 8.35, 4.35
    add_stat_box(s, "9%", "do not drive at all", rx, 1.55, rw, 0.92, num_color=CRIMSON, accent_color=CRIMSON, num_size=30)
    add_stat_box(s, "20%", "drive with some limitations", rx, 2.62, rw, 0.92, num_color=GOLD, accent_color=GOLD, num_size=30)
    add_stat_box(s, "55%", "of age 80+ have limitations or don't drive", rx, 3.69, rw, 0.92, num_color=CRIMSON, accent_color=CRIMSON, num_size=30, label_size=10)
    add_insight_box(s, "18% of those who cannot drive have had to miss, cancel, or reschedule a "
                       "medical appointment due to lack of transportation.",
                    rx, 4.85, rw, 1.3, style="warn", size=12)
    print("Slide 14: Driving Status — OK")

def slide_15_barriers():
    s = base_slide("TRANSPORTATION · SECTION 03",
                   "Unsafe Sidewalks Are the #1 Transportation Barrier for Every Group",
                   TEAL, 24, num=15)
    cats = ["Lack of maintained sidewalks", "Public transit unavailable / inconvenient",
            "Physical limitations", "Transport not available where needed",
            "No one to depend on for a ride", "Cost too much"]
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED, cats,
              [("Does not drive", [52, 24, 29, 22, 20, 14]),
               ("Drives w/ limits", [43, 34, 16, 20, 11, 12]),
               ("Drives, no limits", [30, 30, 4, 12, 5, 7])],
              0.6, 1.5, 12.1, 4.45, [CRIMSON, GOLD, TEAL],
              title="Transportation Difficulties by Driving Status (% with ≥1 difficulty)",
              legend=True, percent=True, gap_width=50)
    add_insight_box(s, "Lack of maintained sidewalks is the top barrier across every driving group — "
                       "cited by 52% of non-drivers, 43% of limited drivers, and 30% of unrestricted drivers.",
                    0.6, 6.1, 12.1, 0.95, style="teal", size=12.5)
    print("Slide 15: Transportation Barriers — OK")

def slide_16_walkability():
    s = base_slide("TRANSPORTATION · SECTION 03", "Walkability Satisfaction Declines with Age",
                   TEAL, 28, num=16)
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
              [("Completely/Very Satisfied", [51, 49, 36, 47]),
               ("Somewhat Satisfied", [35, 30, 40, 34]),
               ("Slightly/Not at All", [14, 21, 24, 19])],
              0.6, 1.55, 6.3, 4.3, [GREEN, GOLD, CRIMSON],
              title="Walkability Satisfaction by Age (%)", legend=True, percent=True)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Exercise", "Reach local businesses", "Errands", "Get to public transit",
               "Socialize", "Parks", "Library"],
              [("Share", [83, 49, 48, 35, 33, 31, 26])],
              7.05, 1.55, 5.65, 4.3, [TEAL],
              title="Top Reasons for Walking (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=45)
    add_insight_box(s, "Exercise (83%) and local business access (49%) are the top reasons residents "
                       "walk — making safe, accessible streets a direct health and economic intervention.",
                    0.6, 6.05, 12.1, 0.95, style="green", size=12.5)
    print("Slide 16: Walkability — OK")

def slide_17_voice_transport():
    s = base_slide("TRANSPORTATION · SECTION 03", "In Their Own Words: Getting Around Belmont",
                   TEAL, 28, num=17)
    add_quote_box(s,
        "Difficulties of transportation — shopping must be done by car from my neighborhood. I still "
        "drive myself but if I couldn't, life could become more difficult.",
        "— Belmont Resident, 2025 COA Survey",
        0.6, 1.55, 6.0, 2.4, bg_color=TEAL_LIGHT, accent_color=TEAL, quote_size=13)
    add_quote_box(s,
        "Belmont is not a friendly place for people with modest physical limitations. The sidewalks "
        "are in poor repair, traffic is dangerous.",
        "— Belmont Resident, 2025 COA Survey",
        6.75, 1.55, 5.95, 2.4, bg_color=TEAL_LIGHT, accent_color=TEAL, quote_size=13)
    bw, gap = 3.95, 0.13
    bx = 0.6
    add_stat_box(s, "18%", "of non-drivers missed a medical appointment", bx, 4.35, bw, 1.5, num_color=CRIMSON, accent_color=CRIMSON, num_size=40, label_size=11)
    add_stat_box(s, "52%", "of non-drivers cite unsafe sidewalks", bx + bw + gap, 4.35, bw, 1.5, num_color=TEAL, accent_color=TEAL, num_size=40, label_size=11)
    add_stat_box(s, "55%", "of those 80+ have driving limitations", bx + 2 * (bw + gap), 4.35, bw, 1.5, num_color=NAVY, accent_color=NAVY, num_size=40, label_size=11)
    print("Slide 17: Transportation Voices — OK")

# ---- SECTION 4: HEALTH, DISABILITY & CAREGIVING --------------------------- #
def slide_18_divider():
    section_divider("04", "Health, Disability & Caregiving",
                    "Changing conditions — and the residents quietly providing care",
                    bg=PURPLE, num=18)
    print("Slide 18: Section 04 Divider — OK")

def slide_19_disability():
    s = base_slide("HEALTH & CAREGIVING · SECTION 04",
                   "1 in 4 Residents Age 65+ Lives with at Least One Disability", PURPLE, 26, num=19)
    # Left: stacked breakdown bar (manual)
    add_text_box(s, "DISABILITY STATUS, RESIDENTS 65+ (ACS)", 0.6, 1.45, 5.7, 0.3, size=10, color=NAVY, bold=True)
    bx, by, bw, bh = 0.6, 1.85, 5.7, 0.62
    segs = [("No disability", 75, SLATE), ("One disability", 14, TEAL), ("Two or more", 11, CRIMSON)]
    cx = bx
    for lbl, pct, col in segs:
        seg_w = bw * pct / 100.0
        add_rect(s, cx, by, seg_w, bh, col)
        cx += seg_w
    # legend rows
    ly = by + bh + 0.18
    for lbl, pct, col in segs:
        add_rect(s, bx, ly + 0.02, 0.18, 0.18, col)
        add_text_box(s, f"{pct}%  {lbl}", bx + 0.28, ly - 0.04, 5.2, 0.3, size=11.5, color=INK, bold=True, space_after=0)
        ly += 0.33
    # disability types progress bars
    add_text_box(s, "DISABILITY TYPES (ACS 65+)", 0.6, ly + 0.05, 5.7, 0.3, size=10, color=NAVY, bold=True)
    yy = ly + 0.4
    for lbl, pct, col in [("Ambulatory difficulty", 11, PURPLE), ("Independent-living limitation", 11, PURPLE),
                          ("Hearing difficulty", 10, TEAL), ("Cognitive difficulty", 7, GOLD),
                          ("Self-care difficulty", 5, SLATE)]:
        yy = add_progress_bar(s, lbl, pct, 0.6, yy, 5.7, bar_height=0.16, fill_color=col, label_size=10.5) + 0.07
    # Right: impairment column chart + insight
    add_chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED,
              ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
              [("Limiting impairment", [7, 9, 31, 13])],
              6.7, 1.5, 6.0, 3.55, [PURPLE],
              title="% with Community-Limiting Impairment (Survey)",
              data_labels=True, legend=False, percent=True, gap_width=55, max_scale=40)
    add_insight_box(s, "The likelihood of impairment increases sharply with age — jumping from 9% in "
                       "the 70s to 31% among those age 80+. This cohort needs the most targeted support.",
                    6.7, 5.25, 6.0, 1.4, style="purple", size=12.5)
    print("Slide 19: Disability & Impairment — OK")

def slide_20_caregiving():
    s = base_slide("HEALTH & CAREGIVING · SECTION 04",
                   "41% of Belmont Respondents Are or Recently Were a Caregiver", PURPLE, 25, num=20)
    add_chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED,
              ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
              [("Caregiving", [49, 40, 31, 41])],
              0.6, 1.5, 6.2, 2.45, [GOLD],
              title="% Currently or Recently Caregiving", data_labels=True, legend=False,
              percent=True, gap_width=55, max_scale=60)
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["Age 60–69", "Age 70–79", "Age 80+"],
              [("Very/Somewhat Easy", [19, 23, 27]), ("Neither", [15, 22, 16]),
               ("Very/Somewhat Challenging", [66, 55, 57])],
              0.6, 4.15, 6.2, 2.55, [GREEN, GOLD, CRIMSON],
              title="Degree of Caregiving Challenge (%)", legend=True, percent=True)
    # right 2x2 deterioration
    gx, gy, cw, ch, gp = 7.1, 1.5, 2.7, 1.25, 0.22
    add_stat_box(s, "50%", "social life deteriorated", gx, gy, cw, ch, num_color=CRIMSON, accent_color=CRIMSON, num_size=32, label_size=10)
    add_stat_box(s, "39%", "mental health worsened", gx + cw + gp, gy, cw, ch, num_color=PURPLE, accent_color=PURPLE, num_size=32, label_size=10)
    add_stat_box(s, "32%", "physical health worsened", gx, gy + ch + gp, cw, ch, num_color=TEAL, accent_color=TEAL, num_size=32, label_size=10)
    add_stat_box(s, "23%", "finances declined", gx + cw + gp, gy + ch + gp, cw, ch, num_color=GOLD, accent_color=GOLD, num_size=32, label_size=10)
    add_text_box(s, "Among caregivers who found the experience challenging", gx, gy + 2 * ch + gp + 0.05, 5.6, 0.3, size=10.5, color=SLATE, italic=True)
    add_insight_box(s, "57% of Belmont caregivers found providing care very or somewhat challenging. "
                       "Among those, 50% reported social-life deterioration — five times the rate of "
                       "caregivers who found it easy.",
                    gx, 4.55, 5.62, 2.15, style="warn", size=13)
    print("Slide 20: Caregiving Rates & Burden — OK")

def slide_21_conditions_supports():
    s = base_slide("HEALTH & CAREGIVING · SECTION 04", "What Caregivers Are Managing — and What They Need",
                   PURPLE, 26, num=21)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Frailty / mobility impairment", "Chronic disease", "Recovering from surgery",
               "Alzheimer's / dementia", "Undiagnosed forgetfulness", "Psychological condition",
               "Sensory impairment"],
              [("Share", [60, 30, 28, 27, 26, 22, 20])],
              0.6, 1.5, 6.05, 4.05, [PURPLE],
              title="Conditions of Care Recipient (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=45)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Informal family & friends", "Formal in-home caregiver", "On-call medical professionals",
               "Informational resources", "Transportation", "Support groups", "Adult day program",
               "Respite care"],
              [("Share", [40, 39, 21, 20, 18, 14, 12, 11])],
              6.85, 1.5, 5.85, 4.05, [TEAL],
              title="Most Valuable Caregiving Supports (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=40)
    add_insight_box(s, "Caregivers value a combination of direct clinical care, social services, and "
                       "emotional support. Notably, 18% identified transportation as a critical caregiving "
                       "support — connecting mobility to health outcomes.",
                    0.6, 5.7, 12.1, 0.95, style="purple", size=12.5)
    print("Slide 21: Care Conditions & Supports — OK")

def slide_22_substance():
    s = base_slide("HEALTH & CAREGIVING · SECTION 04", "Substance Misuse Has Touched 1 in 4 Belmont Families",
                   PURPLE, 26, num=22)
    add_text_box(s, "25%", 0, 1.55, SW, 1.7, font=TITLE_FONT, size=96, color=CRIMSON, bold=True,
                 align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "of respondents have been personally affected by — or have family members affected "
                    "by — substance misuse",
                 3.0, 3.35, 7.33, 0.8, size=16, color=INK, align=PP_ALIGN.CENTER, line_spacing=1.1, space_after=0)
    bw, gap = 3.4, 0.3
    bx = (SW - (3 * bw + 2 * gap)) / 2
    add_stat_box(s, "32%", "Age 60–69  (highest rate)", bx, 4.45, bw, 1.15, num_color=CRIMSON, accent_color=CRIMSON, num_size=34, label_size=11)
    add_stat_box(s, "26%", "Age 70–79", bx + bw + gap, 4.45, bw, 1.15, num_color=GOLD, accent_color=GOLD, num_size=34, label_size=11)
    add_stat_box(s, "13%", "Age 80+", bx + 2 * (bw + gap), 4.45, bw, 1.15, num_color=SLATE, accent_color=SLATE, num_size=34, label_size=11)
    add_insight_box(s, "Substance misuse is not just a youth issue. 25% of older Belmont residents are "
                       "navigating its effects — and programming and resources should reflect this reality.",
                    1.6, 5.85, 10.1, 0.85, style="warn", size=12.5)
    print("Slide 22: Substance Misuse — OK")

# ---- SECTION 5: BEECH STREET CENTER --------------------------------------- #
def slide_23_divider():
    section_divider("05", "The Beech Street Center",
                    "How residents use the Center, what holds them back, and what they want more of",
                    bg=GREEN, num=23)
    print("Slide 23: Section 05 Divider — OK")

def slide_24_participation():
    s = base_slide("BEECH STREET CENTER · SECTION 05",
                   "Participation Doubles Between the 60s and 70s — the 60s Are the Opportunity",
                   GREEN, 23, num=24)
    add_chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED,
              ["Age 60–69", "Age 70–79", "Age 80+"],
              [("Participation", [32, 56, 60])],
              0.6, 1.6, 6.2, 4.0, [GREEN],
              title="% Who Have Used BSC Programs or Services", data_labels=True, legend=False,
              percent=True, gap_width=60, max_scale=70)
    rx, rw = 7.1, 5.6
    add_text_box(s, "HOW OFTEN PARTICIPANTS ATTEND", rx, 1.55, rw, 0.3, size=11, color=NAVY, bold=True)
    yy = 1.95
    for lbl, pct, col in [("2+ times a week", 17, NAVY), ("About once a week", 10, TEAL),
                          ("A few times a month", 13, GREEN), ("About once a month", 12, GOLD),
                          ("A few times a year only", 48, SLATE)]:
        yy = add_progress_bar(s, lbl, pct, rx, yy, rw, fill_color=col) + 0.13
    add_insight_box(s, "While 60% of those age 80+ participate, only 32% of those in their 60s do — "
                       "despite this being the fastest-growing cohort. The 60s represent the greatest "
                       "untapped growth opportunity for the BSC.",
                    rx, yy + 0.05, rw, 1.45, style="green", size=12)
    print("Slide 24: Participation Rates — OK")

def slide_25_barriers():
    s = base_slide("BEECH STREET CENTER · SECTION 05", "69% of Non-Participants Don't Know What the BSC Offers",
                   GREEN, 26, num=25)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Don't know what's offered", "Still working", "Don't need services",
               "Not interested in programs", "Don't identify with people there", "Don't have time",
               "Participate elsewhere", "Lack of parking"],
              [("Regular use", [9, 11, 23, 15, 6, 14, 10, 17]),
               ("A few times a year", [20, 22, 30, 22, 15, 16, 15, 10]),
               ("Never", [69, 34, 31, 23, 14, 13, 6, 3])],
              0.6, 1.5, 12.1, 4.05, [GREEN, GOLD, CRIMSON],
              title="Factors Limiting Attendance at the BSC (% by frequency of use)",
              legend=True, percent=True, gap_width=40)
    add_insight_box(s, "The awareness gap is extraordinary — 69% of non-participants have never learned "
                       "what the BSC offers. No amount of program improvement will drive engagement if "
                       "residents don't know the programs exist.",
                    0.6, 5.7, 12.1, 0.95, style="warn", size=12.5)
    print("Slide 25: Barriers to Participation — OK")

def slide_26_facilitators():
    s = base_slide("BEECH STREET CENTER · SECTION 05", "What Would Bring More Residents to the Beech Street Center",
                   GREEN, 25, num=26)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["More knowledge about programs", "Programs better suited to my needs",
               "Programs offered at nights", "Programs offered on weekends", "More people like myself",
               "Cost reduced or eliminated", "Included residents of all ages", "More remote programs"],
              [("Regular use", [15, 27, 28, 34, 16, 22, 6, 11]),
               ("A few times a year", [35, 33, 22, 19, 18, 12, 13, 10]),
               ("Never", [42, 24, 14, 14, 15, 7, 14, 8])],
              0.6, 1.45, 8.0, 4.4, [GREEN, GOLD, CRIMSON],
              title="What Would Increase Likelihood of BSC Attendance (%)",
              legend=True, percent=True, gap_width=40)
    rx, rw = 8.8, 3.9
    add_insight_box(s, "would attend if they had more knowledge about what's offered — the most actionable lever.",
                    rx, 1.55, rw, 1.35, style="green", size=11.5, title="42% of non-participants")
    add_insight_box(s, "would attend if programs were better suited to their needs — a programming design challenge.",
                    rx, 3.05, rw, 1.35, style="gold", size=11.5, title="26%")
    add_insight_box(s, "each want evening and weekend programming — accommodating the 41% still working in their 60s.",
                    rx, 4.55, rw, 1.35, style="teal", size=11.5, title="19%")
    print("Slide 26: What Would Increase Participation — OK")

def slide_27_priorities():
    s = base_slide("BEECH STREET CENTER · SECTION 05", "What Residents Want More Of", GREEN, 28, num=27)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Guest speakers / lectures", "Indoor exercise", "Educational courses", "Arts programs",
               "Wellness programs", "Performances", "Outdoor exercise", "Technology skills",
               "Day trips", "Volunteer opportunities"],
              [("Share", [52, 43, 40, 34, 34, 32, 30, 27, 23, 23])],
              0.6, 1.5, 6.05, 4.5, [GREEN],
              title="Program Expansion Priorities (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=35, label_size=8)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Info / referral on local resources", "Professional services (legal, financial)",
               "Transportation to medical appts", "In-home programs", "Non-medical transportation",
               "Caregiver programs", "Lunch / food offerings", "Mental health services"],
              [("Share", [41, 28, 22, 22, 19, 15, 14, 9])],
              6.85, 1.5, 5.85, 4.5, [TEAL],
              title="Service Expansion Priorities (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=40, label_size=8)
    add_insight_box(s, "Guest speakers and lectures (52%), indoor exercise (43%), and educational courses "
                       "(40%) are the top three program priorities across all user groups — and are all "
                       "achievable within existing BSC facilities.",
                    0.6, 6.15, 12.1, 0.9, style="green", size=12.5)
    print("Slide 27: Program & Service Priorities — OK")

def slide_28_communication():
    s = base_slide("BEECH STREET CENTER · SECTION 05", "How to Reach Residents — and the Digital Divide",
                   GREEN, 27, num=28)
    add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED,
              ["Belmont Voice (newspaper)", "Print newsletter", "Online newsletter", "Email or text",
               "Town website", "COA website", "Word of mouth", "Social media"],
              [("Share", [59, 44, 36, 33, 26, 22, 14, 8])],
              0.6, 1.5, 6.0, 4.3, [NAVY],
              title="Preferred Information Sources (%)", data_labels=True, legend=False,
              percent=True, hide_value_axis=True, gap_width=40)
    # Right: tech confidence 4-segment stacked manual bars
    rx, rw = 6.95, 5.75
    add_text_box(s, "TECHNOLOGY CONFIDENCE BY TASK (%)", rx, 1.5, rw, 0.3, size=11, color=NAVY, bold=True)
    tasks = [
        ("Finding info online", 82, 9, 4, 5),
        ("Submitting applications", 75, 10, 7, 8),
        ("Managing money online", 77, 7, 6, 10),
        ("Staying safe online", 63, 17, 13, 7),
        ("Virtual medical appts", 71, 8, 6, 15),
        ("Registering for events", 79, 8, 5, 8),
    ]
    seg_cols = [GREEN, GOLD, CRIMSON, SLATE]
    yy = 1.9
    barw = rw
    for name, a, b, c, d in tasks:
        add_text_box(s, name, rx, yy, rw, 0.22, size=10, color=INK, space_after=0)
        ty = yy + 0.22
        cx = rx
        for pct, col in zip([a, b, c, d], seg_cols):
            seg_w = barw * pct / 100.0
            add_rect(s, cx, ty, seg_w, 0.18, col)
            cx += seg_w
        yy = ty + 0.18 + 0.16
    # legend
    leg = [("Confident", GREEN), ("Needs practice", GOLD), ("Not confident", CRIMSON), ("N/A", SLATE)]
    lx = rx
    for lbl, col in leg:
        add_rect(s, lx, yy + 0.02, 0.16, 0.16, col)
        add_text_box(s, lbl, lx + 0.22, yy - 0.03, 1.45, 0.25, size=9.5, color=INK, space_after=0)
        lx += 1.45
    add_insight_box(s, "30% of respondents need more practice or are not confident staying safe online "
                       "— a critical cybersecurity vulnerability for a population increasingly targeted by fraud.",
                    0.6, 6.0, 6.0, 1.05, style="warn", size=11.5)
    print("Slide 28: Communication & Technology — OK")

# ---- SECTION 6: INCLUSION ------------------------------------------------- #
def slide_29_divider():
    section_divider("06", "Inclusion & Social Connection",
                    "Whether residents feel they belong — and the ties that sustain them",
                    bg=NAVY, num=29)
    print("Slide 29: Section 06 Divider — OK")

def slide_30_excluded():
    s = base_slide("INCLUSION · SECTION 06", "Nearly 1 in 4 Residents Have Felt Excluded in Belmont",
                   NAVY, 27, num=30)
    add_text_box(s, "23%", 0.6, 1.45, 3.0, 1.2, font=TITLE_FONT, size=66, color=CRIMSON, bold=True, space_after=0)
    add_text_box(s, "reported feeling excluded in Belmont in the past 5 years", 0.6, 2.65, 5.6, 0.5,
                 size=12.5, color=INK, bold=True, line_spacing=1.0)
    add_text_box(s, "REASONS FOR EXCLUSION  (among the 23% who felt excluded)", 0.6, 3.25, 5.7, 0.3, size=10, color=NAVY, bold=True)
    yy = 3.62
    for lbl, pct, col in [("Age", 42, CRIMSON), ("Income", 28, GOLD), ("Political views", 28, PURPLE),
                          ("Other reason", 22, SLATE), ("Disability", 12, TEAL)]:
        yy = add_progress_bar(s, lbl, pct, 0.6, yy, 5.7, fill_color=col, label_size=11) + 0.10
    # Right: officials stacked
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["< 15 yrs", "15–24 yrs", "25–34 yrs", "35–44 yrs", "45+ yrs"],
              [("Agree", [37, 36, 41, 35, 23]), ("Neither", [42, 41, 35, 35, 34]),
               ("Disagree", [21, 24, 25, 31, 43])],
              6.6, 1.5, 6.1, 3.85, [GREEN, GOLD, CRIMSON],
              title="Do Local Officials Consider Older Residents? (by tenure)",
              legend=True, percent=True)
    add_insight_box(s, "43% of residents who have lived in Belmont 45+ years disagree that officials "
                       "consider their interests — the highest skepticism of any group.",
                    6.6, 5.55, 6.1, 1.15, style="warn", size=12.5)
    print("Slide 30: Feeling Excluded — OK")

def slide_31_social():
    s = base_slide("INCLUSION · SECTION 06", "Most Residents Are Connected — But Isolation Risks Are Real",
                   NAVY, 26, num=31)
    add_chart(s, XL_CHART_TYPE.BAR_STACKED_100,
              ["Get together in person", "Talk on phone / Zoom", "Email / social media"],
              [("Every day", [24, 44, 60]), ("Weekly", [45, 38, 25]),
               ("Monthly", [25, 14, 9]), ("A few times / never", [6, 4, 6])],
              0.6, 1.55, 7.2, 4.5, [NAVY, TEAL, GOLD, SLATE],
              title="Frequency of Social Contact by Mode (%)", legend=True, percent=True)
    rx, rw = 8.15, 4.55
    add_stat_box(s, "14%", "don't know a nearby neighbor they can rely on for help", rx, 1.55, rw, 1.0, num_color=CRIMSON, accent_color=CRIMSON, num_size=30, label_size=10.5)
    add_stat_box(s, "50%", "don't know who to contact for social services", rx, 2.7, rw, 1.0, num_color=NAVY, accent_color=NAVY, num_size=30, label_size=10.5)
    add_stat_box(s, "13%", "of those 80+ never or rarely use email / social media", rx, 3.85, rw, 1.0, num_color=GOLD, accent_color=GOLD, num_size=30, label_size=10.5)
    add_insight_box(s, "Social isolation is a serious health risk for older adults. 14% have no one "
                       "nearby to rely on, and 50% lack knowledge of available services.",
                    rx, 5.0, rw, 1.2, style="navy", size=12)
    print("Slide 31: Social Connections — OK")

def slide_32_voice_belonging():
    s = base_slide("INCLUSION · SECTION 06", "In Their Own Words: Feeling Heard and Respected", NAVY, 27, num=32)
    add_quote_box(s,
        "Just treat us with respect. We're part of Belmont too, Belmont is not just about kids. "
        "it's about older folks too.",
        "— Belmont Resident, 2025 COA Survey", 0.6, 1.5, 12.1, 1.05, bg_color=QUOTE_TINT, accent_color=NAVY, quote_size=13)
    add_quote_box(s,
        "Senior citizens have contributed much to the Belmont community… The town of Belmont currently "
        "makes me feel irrelevant and burdensome.",
        "— Belmont Resident, 2025 COA Survey", 0.6, 2.65, 5.95, 1.5, bg_color=QUOTE_TINT, accent_color=NAVY, quote_size=12.5)
    add_quote_box(s,
        "Despite all the great things Beech St Center does, it's hard to feel like seniors count when "
        "important decisions are made without including COA + other community.",
        "— Belmont Resident, 2025 COA Survey", 6.75, 2.65, 5.95, 1.5, bg_color=QUOTE_TINT, accent_color=NAVY, quote_size=12.5)
    add_rounded_rect(s, 0.6, 4.35, 12.1, 1.5, NAVY, radius=0.06)
    add_text_box(s, "These voices reflect a systemic trust gap between older residents and the "
                    "institutions meant to serve them. Restoring that trust requires transparent "
                    "communication, inclusive decision-making, and visible action.",
                 0.95, 4.5, 11.4, 1.2, size=14, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE,
                 line_spacing=1.12, space_after=0)
    print("Slide 32: Resident Voice — Belonging — OK")

# ---- SECTION 7: WHAT RESIDENTS ARE SAYING --------------------------------- #
def slide_33_divider():
    section_divider("07", "What Residents Are Saying",
                    "Direct voices from 1,944 survey responses and open-ended comments",
                    bg=GOLD, sub_color=INK, num=33)
    print("Slide 33: Section 07 Divider — OK")

def _quote_card(slide, text, x, y, w, h, bg, accent, size=11.5):
    add_rounded_rect(slide, x, y, w, h, bg, radius=0.08)
    add_rect(slide, x, y + 0.05, 0.07, h - 0.10, accent)
    tb = slide.shapes.add_textbox(Inches(x + 0.22), Inches(y + 0.08), Inches(w - 0.38), Inches(h - 0.16))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Pt(2); tf.margin_right = Pt(2); tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    p = tf.paragraphs[0]; p.space_before = Pt(0); p.space_after = Pt(0); p.line_spacing = 1.05
    r = p.add_run(); r.text = "“" + text + "”"
    _style_run(r, size, INK, False, True, TITLE_FONT)
    return tb

def slide_34_value():
    s = base_slide("RESIDENT VOICES · SECTION 07", "What Makes Belmont Worth Staying For", GOLD, 28, num=34)
    cols = [
        ("Community & Belonging", TEAL, TEAL_LIGHT, TEAL, [
            "deep personal history - my grandparents moved here almost 100 years ago. My daughter and grandchildren live right around the corner.",
            "I know my neighbors. Its high standards for education, justice, equity, and inclusion.",
            "A wonderful town and as a senior, COA guarantees wonderful programs-outstanding.",
        ]),
        ("Location & Accessibility", NAVY, (240, 244, 250), NAVY, [
            "It's quiet in Belmont even though we are in the middle of everything. I love Belmont!",
            "Safe streets and low crime, can walk to shops and services, access to parks and nature preserves.",
            "I like the small-town feel, the fact that I am likely to run into someone I know.",
        ]),
        ("Safety & Quality of Life", GREEN, GREEN_LIGHT, GREEN, [
            "I'm a city person, so I value the proximity to Boston while living in a safe, friendly community.",
            "A community of nice people and homes. Proximity to Boston and highways. My 'hometown'.",
        ]),
    ]
    cw, gap = 3.95, 0.18
    x = 0.6
    for header, hcol, cardbg, accent, quotes in cols:
        add_rounded_rect(s, x, 1.5, cw, 0.5, hcol, radius=0.12)
        add_text_box(s, header, x, 1.5, cw, 0.5, font=TITLE_FONT, size=13, color=WHITE, bold=True,
                     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        qy = 2.18
        qh = 1.5 if len(quotes) == 2 else 1.5
        # distribute remaining height
        avail = 6.9 - qy
        qh = (avail - (len(quotes) - 1) * 0.15) / len(quotes)
        for q in quotes:
            _quote_card(s, q, x, qy, cw, qh, cardbg, accent, size=11)
            qy += qh + 0.15
        x += cw + gap
    print("Slide 34: What Residents Value — OK")

def slide_35_concerns_bsc():
    s = base_slide("RESIDENT VOICES · SECTION 07", "Concerns & Comments: The Full Picture", GOLD, 28, num=35)
    # left column — concerns
    lx, lw = 0.6, 5.95
    add_rounded_rect(s, lx, 1.5, lw, 0.5, CRIM_LIGHT, radius=0.12)
    add_text_box(s, "What Worries Residents About the Future", lx, 1.5, lw, 0.5, font=TITLE_FONT, size=13,
                 color=CRIMSON, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    concerns = [
        "I am concerned about the high tax and fiscal problems in the town. The continuing increases in taxes may make the town unaffordable.",
        "Financial security, rising real estate taxes, physical limitations, changing neighborhood=isolation/loneliness. Care of roads + sidewalks — safety for walking/driving.",
        "We are witnessing some of our peers moving and started to wonder how we'll manage as we get older.",
    ]
    qy = 2.18
    qh = (6.95 - qy - 2 * 0.15) / 3
    for q in concerns:
        _quote_card(s, q, lx, qy, lw, qh, CRIM_LIGHT, CRIMSON, size=11)
        qy += qh + 0.15
    # right column — BSC
    rx, rw = 6.75, 5.95
    add_rounded_rect(s, rx, 1.5, rw, 0.5, GREEN_LIGHT, radius=0.12)
    add_text_box(s, "What Residents Want from the BSC", rx, 1.5, rw, 0.5, font=TITLE_FONT, size=13,
                 color=GREEN, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    bsc = [
        "Center should be open on Saturdays and open later during the week. Not all older people want to watch a movie in the afternoon.",
        "I get lonely. I WFH 100%. Want more inexpensive ways to meet local people. Would love more 'third places' — Beech St. is good start, but not for people who work.",
        "The BSC needs more quiet spaces for seniors to hang out, chat, read, etc. Senior need to feel that the BSC is an extension to their home.",
    ]
    qy = 2.18
    for q in bsc:
        _quote_card(s, q, rx, qy, rw, qh, GREEN_LIGHT, GREEN, size=11)
        qy += qh + 0.15
    print("Slide 35: Concerns & BSC Voices — OK")

# ---- SECTION 8: RECOMMENDATIONS ------------------------------------------- #
def slide_36_divider():
    section_divider("08", "Recommendations & Action Plan",
                    "Six evidence-based priorities derived from 1,944 resident responses",
                    bg=NAVY, num=36)
    print("Slide 36: Section 08 Divider — OK")

def slide_37_heatmap():
    s = base_slide("RECOMMENDATIONS · SECTION 08", "Six Priorities — Ordered by Data-Driven Urgency",
                   NAVY, 28, num=37)
    cards = [
        ("37%", "🏠 Housing Stability", "Expand tax relief and home-repair access so seniors can afford to stay",
         CRIMSON, "🔴 Critical", CRIMSON),
        ("52%", "🚶 Walkable Streets", "Prioritize sidewalk repair and accessible mobility options",
         CRIMSON, "🔴 Critical", CRIMSON),
        ("69%", "📋 BSC Programming", "Close the awareness gap with outreach, evening hours, and lifelong learning",
         GOLD, "🟡 High Priority", GOLD),
        ("41%", "🤝 Caregiver Support", "Memory café, behavioral health programming, dementia-friendly initiative",
         GOLD, "🟡 High Priority", GOLD),
        ("50%", "📣 Civic Inclusion", "Senior Civic Academy, no-wrong-door policy, Reframing Aging language",
         GOLD, "🟡 High Priority", GOLD),
        ("89%", "🌐 Age-Friendly Belmont", "Integrate age-friendly principles across all town departments by 2035",
         TEAL, "🟢 Important", TEAL),
    ]
    cw, ch, gx, gy, hgap, vgap = 3.95, 1.62, 0.6, 1.45, 0.18, 0.2
    for i, (num, title, desc, top_col, badge, num_col) in enumerate(cards):
        col = i % 3; row = i // 3
        x = gx + col * (cw + hgap); y = gy + row * (ch + vgap)
        add_rounded_rect(s, x, y, cw, ch, WHITE, line_color=BORDER, radius=0.07)
        add_rect(s, x, y, cw, 0.09, top_col)  # colored top border
        # badge
        add_text_box(s, badge, x + cw - 1.65, y + 0.12, 1.55, 0.28, size=9, color=num_col, bold=True,
                     align=PP_ALIGN.RIGHT, space_after=0)
        add_text_box(s, num, x + 0.2, y + 0.18, 1.6, 0.6, font=TITLE_FONT, size=30, color=num_col, bold=True, space_after=0)
        add_text_box(s, title, x + 0.2, y + 0.78, cw - 0.35, 0.35, font=TITLE_FONT, size=14, color=NAVY, bold=True, space_after=0)
        add_text_box(s, desc, x + 0.2, y + 1.12, cw - 0.35, 0.45, size=10.5, color=SLATE, line_spacing=0.98, space_after=0)
    # heat map bar
    add_text_box(s, "URGENCY HEAT MAP", 0.6, 5.0, 5.0, 0.3, size=10, color=NAVY, bold=True)
    segs = [("🏠 Housing", 37, (124, 29, 21)), ("🚶 Walkability", 30, CRIMSON), ("📋 BSC", 22, GOLD),
            ("🤝 Caregiving", 18, PURPLE), ("📣 Inclusion", 14, TEAL), ("🌐 Age-Friendly", 10, GREEN)]
    total = sum(p for _, p, _ in segs)
    bx, by, bw, bh = 0.6, 5.38, 12.1, 0.62
    cx = bx
    for lbl, p, col in segs:
        seg_w = bw * p / total
        add_rect(s, cx, by, seg_w, bh, col)
        add_text_box(s, lbl, cx, by + 0.12, seg_w, 0.4, size=9.5, color=WHITE, bold=True,
                     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        cx += seg_w
    add_text_box(s, "Less Urgent", bx, by + bh + 0.06, 3.0, 0.25, size=9, color=SLATE, space_after=0)
    add_text_box(s, "Most Urgent →", bx + bw - 3.0, by + bh + 0.06, 3.0, 0.25, size=9, color=CRIMSON,
                 bold=True, align=PP_ALIGN.RIGHT, space_after=0)
    print("Slide 37: Priority Heat Map — OK")

def rec_deepdive(num, n_of, title, theme, description, actions, evidence, quote, quote_attr="— Belmont Resident, 2025 COA Survey"):
    s = base_slide(f"RECOMMENDATION {n_of} OF 6", title, theme, 24, num=num)
    # left 55%
    lx, lw = 0.6, 6.7
    add_text_box(s, description, lx, 1.55, lw, 1.9, size=12.5, color=INK, line_spacing=1.15, space_after=6)
    add_text_box(s, "KEY ACTIONS", lx, 3.55, lw, 0.3, size=11, color=theme, bold=True)
    add_bullets(s, actions, lx, 3.9, lw, 3.0, size=11.5, color=INK, bullet="▸", bullet_color=theme, space_after=9, line_spacing=1.05)
    # right 45% — evidence panel
    rx, rw = 7.6, 5.1
    add_rounded_rect(s, rx, 1.55, rw, 2.55, WHITE, line_color=BORDER, radius=0.06)
    add_text_box(s, "SUPPORTING EVIDENCE", rx + 0.25, 1.7, rw - 0.5, 0.3, size=10.5, color=NAVY, bold=True)
    yy = 2.12
    for lbl, pct, disp in evidence:
        # custom bar to allow non-% display like 7,250
        add_text_box(s, lbl, rx + 0.25, yy, (rw - 0.5) * 0.74, 0.3, size=10.5, color=INK, space_after=0)
        add_text_box(s, disp, rx + 0.25 + (rw - 0.5) * 0.74, yy, (rw - 0.5) * 0.26, 0.3, size=11,
                     color=theme, bold=True, align=PP_ALIGN.RIGHT, space_after=0)
        ty = yy + 0.26
        add_rounded_rect(s, rx + 0.25, ty, rw - 0.5, 0.18, BORDER, radius=0.5)
        add_rounded_rect(s, rx + 0.25, ty, max(0.05, (rw - 0.5) * min(pct, 100) / 100.0), 0.18, theme, radius=0.5)
        yy = ty + 0.18 + 0.12
    # quote card
    add_quote_box(s, quote, quote_attr, rx, 4.35, rw, 1.95,
                  bg_color=INSIGHT_STYLES_BG(theme), accent_color=theme, quote_size=12)
    print(f"Slide {num}: Recommendation {n_of} — OK")

def INSIGHT_STYLES_BG(theme):
    return {CRIMSON: CRIM_LIGHT, TEAL: TEAL_LIGHT, GREEN: GREEN_LIGHT,
            PURPLE: PURP_LIGHT, GOLD: GOLD_LIGHT, NAVY: QUOTE_TINT}.get(theme, TEAL_LIGHT)

def slide_38_rec1():
    rec_deepdive(38, 1, "Expand Affordable Housing Options & Financial Relief for Older Residents", CRIMSON,
        "Financial insecurity — driven primarily by property taxes and home maintenance costs — is the "
        "single most commonly cited concern among Belmont's older residents. The Town must expand its "
        "property tax relief infrastructure, connect seniors with affordable home repair resources, and "
        "develop accessible housing options that allow aging in place.",
        ["Expand the senior tax work-off program beyond the $2,000 cap and 25-participant limit",
         "Create a vetted “handy person” provider list for affordable accessibility repairs",
         "Increase community education about ADU permitting, home sharing, and modification assistance",
         "Advocate for income-based property tax deferral mechanisms reflecting Belmont's housing market"],
        [("Home maintenance unaffordable", 55, "55%"), ("Older homeowners cost-burdened", 37, "37%"),
         ("Need repairs but can't afford", 28, "28%")],
        "My property taxes on my modest, but perfect home, are now my highest expense, by far.")

def slide_39_rec2():
    rec_deepdive(39, 2, "Make Belmont's Streets Safe and Accessible for Every Older Resident", TEAL,
        "Walkability is not just a transportation issue — it is a health, independence, and equity issue. "
        "Lack of maintained sidewalks is the #1 transportation barrier cited by every driving group. "
        "Belmont must treat its pedestrian infrastructure as senior health infrastructure.",
        ["Conduct a town-wide sidewalk safety audit prioritizing high-senior-density neighborhoods",
         "Expand BelderBus service routes and hours; recruit volunteer driver program participants",
         "Install curb cuts, accessible crossings, and rest benches along high-use walking corridors",
         "Develop age-friendly walking maps highlighting safe routes, benches, and resting areas"],
        [("Non-drivers cite unsafe sidewalks", 52, "52%"), ("Non-drivers missed medical appts", 18, "18%"),
         ("Age 80+ unsatisfied with walkability", 24, "24%")],
        "Belmont is not a friendly place for people with modest physical limitations. The sidewalks "
        "are in poor repair, traffic is dangerous.")

def slide_40_rec3():
    rec_deepdive(40, 3, "Redesign BSC Programming and Outreach to Reach Every Older Resident", GREEN,
        "The BSC's greatest challenge is not quality — it is awareness and reach. 69% of non-participants "
        "have never learned what it offers. A strategic combination of outreach, evening/weekend "
        "programming, and programming that matches stated resident interests could dramatically expand engagement.",
        ["Launch evening and weekend programming to reach the 41% of 60s respondents still working",
         "Mail a postcard to every resident turning 75 explaining BSC services and how to enroll",
         "Host annual open houses and newcomer breakfasts to reduce first-time-visit barriers",
         "Develop a lifelong learning series with guest lectures, tech skills, and wellness programming"],
        [("Non-participants unaware of offerings", 69, "69%"), ("Would participate with more info", 42, "42%"),
         ("Want guest speakers", 52, "52%")],
        "I really don't know much about what goes on there. Maybe an annual open house for new/potential "
        "members would be helpful.")

def slide_41_rec4():
    rec_deepdive(41, 4, "Build a Dedicated Caregiver Support Infrastructure at the COA", PURPLE,
        "41% of Belmont respondents are or recently were caregivers — and 57% found it very or somewhat "
        "challenging. The social, mental, and physical toll on caregivers is severe and documented. The "
        "COA must become a resource hub for this large, often invisible population.",
        ["Launch a monthly memory café and caregiver support group co-facilitated by a licensed social worker",
         "Partner with Youth and Families on lifespan behavioral health programming",
         "Apply for Massachusetts Dementia Friendly Community designation",
         "Create a caregiver case manager position to connect families to resources before a crisis occurs"],
        [("Currently or recently caregiving", 41, "41%"), ("Social life deteriorated", 50, "50%"),
         ("Mental health worsened", 39, "39%")],
        "When I was taking care of my mom, I found the COA and the newly formed caregiver support group invaluable.")

def slide_42_rec5():
    rec_deepdive(42, 5, "Restore Trust and Belonging Between Older Residents and Town Leadership", NAVY,
        "31% of respondents disagree that local officials consider the interests of older residents — "
        "rising to 43% among the longest-tenured residents. This erosion of trust is documented, "
        "measurable, and must be actively addressed through communication, transparency, and meaningful "
        "inclusion in decision-making.",
        ["Implement Reframing Aging language across all Town communications and staff training",
         "Launch a Senior Civic Academy teaching residents how to engage local policymakers",
         "Establish a 'no wrong door' policy so residents access services regardless of entry point",
         "Update the COA website to clearly state who to contact, for what, and expected response times"],
        [("Don't know who to contact", 50, "50%"), ("Disagree officials consider them", 31, "31%"),
         ("45+ yr residents who distrust", 43, "43%")],
        "These changes are being decided for us, not with us.")

def slide_43_rec6():
    rec_deepdive(43, 6, "Make Age-Friendly Principles the Foundation of All Town Planning", TEAL,
        "Belmont was designated an Age-Friendly Town in 2018. That designation must move from symbolic to "
        "operational — integrated into every department, every zoning decision, every public space design, "
        "and every communication strategy. The data makes the urgency clear: 7,250 older residents are coming by 2035.",
        ["Integrate age-friendly principles into municipal planning, zoning, transportation, and public health",
         "Maintain an active Age-Friendly Committee with cross-departmental representation",
         "Explore satellite BSC programming locations closer to underserved neighborhoods",
         "Develop an older adult discount program with local Belmont businesses"],
        [("Want to remain in Belmont", 89, "89%"), ("Have disability (65+, ACS)", 25, "25%"),
         ("Projected older residents by 2035", 100, "7,250")],
        "It's time to make aging seniors as high a priority as schools are for young families.")

def slide_44_timeline():
    s = base_slide("RECOMMENDATIONS · SECTION 08", "A Three-Phase Action Roadmap", NAVY, 28, num=44)
    cols = [
        ("Phase 1 · 0–6 Months", CRIMSON, CRIM_LIGHT, [
            "Launch COA strategic planning process",
            "Send postcard outreach to residents turning 75",
            "Launch BSC awareness campaign",
            "Review property tax relief eligibility",
            "Draft BSC mission statement"]),
        ("Phase 2 · 6–18 Months", GOLD, GOLD_LIGHT, [
            "Launch evening and weekend programming",
            "Establish volunteer driver program",
            "Publish home modification provider list",
            "Pilot Senior Civic Academy",
            "Apply for Dementia Friendly designation"]),
        ("Phase 3 · 18–36 Months", TEAL, TEAL_LIGHT, [
            "Complete and adopt formal strategic plan",
            "Evaluate satellite BSC locations",
            "Launch full ADU education initiative",
            "Integrate age-friendly principles across departments",
            "Complete sidewalk safety audit town-wide"]),
    ]
    cw, gap, gx, gy, ch = 3.95, 0.18, 0.6, 1.95, 4.55
    # connecting dashed line + markers across top third
    line_y = gy + 0.55
    ln = s.shapes.add_connector(2, Inches(gx + 0.4), Inches(line_y), Inches(gx + 3 * cw + 2 * gap - 0.4), Inches(line_y))
    ln.line.color.rgb = _rgb(GOLD); ln.line.width = Pt(2)
    try:
        ln.line.dash_style = 4  # dash
    except Exception:
        pass
    for i, (header, hcol, bg, items) in enumerate(cols):
        x = gx + i * (cw + gap)
        add_rounded_rect(s, x, gy, cw, ch, bg, radius=0.05)
        # marker circle
        mc = add_rect(s, x + cw / 2 - 0.16, line_y - 0.16, 0.32, 0.32, hcol, shape=MSO_SHAPE.OVAL)
        _line(mc, WHITE, 2.0)
        add_rounded_rect(s, x + 0.25, gy + 0.85, cw - 0.5, 0.55, hcol, radius=0.12)
        add_text_box(s, header, x + 0.25, gy + 0.85, cw - 0.5, 0.55, font=TITLE_FONT, size=14, color=WHITE,
                     bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
        add_bullets(s, items, x + 0.3, gy + 1.6, cw - 0.55, ch - 1.7, size=12, color=INK,
                    bullet="→", bullet_color=hcol, space_after=10, line_spacing=1.05)
    print("Slide 44: Implementation Timeline — OK")

def slide_45_numbers():
    s = base_slide("RECOMMENDATIONS · SECTION 08", "The Data Speaks Clearly", NAVY, 28, num=45)
    stats = [
        ("1,944", "residents surveyed", NAVY), ("25%", "of Belmont is age 60+", TEAL),
        ("7,250", "projected older residents by 2035", NAVY), ("89%", "want to remain in Belmont", TEAL),
        ("37%", "housing cost-burdened", CRIMSON), ("55%", "couldn't afford home maintenance", CRIMSON),
        ("28%", "can't afford needed repairs", CRIMSON), ("52%", "of non-drivers cite unsafe sidewalks", CRIMSON),
        ("69%", "unaware of BSC offerings", GREEN), ("41%", "are or recently were caregivers", PURPLE),
        ("57%", "found caregiving challenging", PURPLE), ("50%", "don't know who to contact for services", NAVY),
    ]
    cw, ch, gx, gy, hgap, vgap = 2.92, 1.5, 0.6, 1.5, 0.16, 0.18
    for i, (num, lbl, col) in enumerate(stats):
        c = i % 4; r = i // 4
        x = gx + c * (cw + hgap); y = gy + r * (ch + vgap)
        add_stat_box(s, num, lbl, x, y, cw, ch, num_color=col, accent_color=col, num_size=30, label_size=10.5)
    print("Slide 45: By the Numbers — OK")

def slide_46_cta():
    s = new_slide()
    add_bg(s, NAVY)
    add_section_label(s, "CALL TO ACTION · SECTION 08", GOLD, x=0.6, y=0.4)
    add_text_box(s, "These Are Belmont's Neighbors' Voices", 0.6, 0.75, 12.1, 0.8, font=TITLE_FONT,
                 size=30, color=WHITE, bold=True, space_after=0)
    # quote block
    add_rounded_rect(s, 1.6, 1.95, 10.1, 1.85, NAVY_MID, line_color=GOLD, line_w=2.0, radius=0.05)
    add_text_box(s, "“Just treat us with respect. We're part of Belmont too, Belmont is not just "
                    "about kids. it's about older folks too.”",
                 2.0, 2.15, 9.3, 1.25, font=TITLE_FONT, size=21, color=WHITE, italic=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1, space_after=0)
    add_text_box(s, "— Belmont Resident, 2025 COA Survey", 2.0, 3.4, 9.3, 0.35, size=12, color=GOLD,
                 bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "1,944 residents responded. Their message is unambiguous.", 0.6, 4.35, 12.1, 0.55,
                 font=TITLE_FONT, size=20, color=WHITE, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "Every recommendation in this presentation was derived from real residents of Belmont "
                    "— older adults who took time to tell the Town what they need.",
                 2.0, 5.0, 9.33, 0.7, size=14, color=SOFT_BLUE, align=PP_ALIGN.CENTER, line_spacing=1.1, space_after=0)
    add_text_box(s, "The data is clear. The path is defined. What remains is the will to act.",
                 0.6, 5.85, 12.1, 0.5, size=13, color=GOLD, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_rect(s, 0, SH - 0.08, SW, 0.08, GOLD)
    add_slide_number(s, 46)
    print("Slide 46: Call to Action — OK")

def slide_47_next_steps():
    s = base_slide("NEXT STEPS · SECTION 08", "Recommended Next Steps for the Town of Belmont", NAVY, 26, num=47)
    cards = [
        ("📋 Adopt this Report", "Formally accept the 2025 Needs Assessment findings and present them to the Select Board, COA Board, and relevant town departments."),
        ("🗺 Commission a Strategic Plan", "Direct the COA to develop a formal 3-year strategic plan using these findings as the evidence base."),
        ("🏠 Convene a Housing Task Force", "Establish a cross-departmental working group to address the housing affordability and modification gap."),
        ("📢 Launch Awareness Campaign", "Fund and execute a targeted BSC awareness campaign before the next fiscal year begins."),
        ("🚶 Prioritize Sidewalk Audit", "Commission a sidewalk safety audit of high-senior-density neighborhoods within 90 days."),
        ("🤝 Designate a Caregiver Champion", "Assign a staff member or volunteer lead to coordinate caregiver support programming at the COA."),
    ]
    cw, ch, gx, gy, hgap, vgap = 5.95, 1.62, 0.6, 1.55, 0.18, 0.2
    for i, (title, desc) in enumerate(cards):
        c = i % 2; r = i // 2
        x = gx + c * (cw + hgap); y = gy + r * (ch + vgap)
        add_rounded_rect(s, x, y, cw, ch, WHITE, line_color=BORDER, radius=0.06)
        add_rect(s, x, y + 0.08, 0.09, ch - 0.16, NAVY)
        add_text_box(s, title, x + 0.28, y + 0.16, cw - 0.5, 0.4, font=TITLE_FONT, size=15, color=NAVY, bold=True, space_after=0)
        add_text_box(s, desc, x + 0.28, y + 0.6, cw - 0.5, 0.95, size=11.5, color=SLATE, line_spacing=1.05, space_after=0)
    print("Slide 47: Next Steps — OK")

def slide_48_closing():
    s = new_slide()
    add_bg(s, NAVY)
    add_text_box(s, "TOWN OF BELMONT  ·  COUNCIL ON AGING & BEECH STREET CENTER", 0.6, 0.6, 12.1, 0.4,
                 font=BODY_FONT, size=11, color=GOLD, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "Thank You", 0.6, 2.1, 12.1, 1.0, font=TITLE_FONT, size=38, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "For your commitment to Belmont's older residents", 0.6, 3.15, 12.1, 0.55,
                 font=TITLE_FONT, size=20, color=SOFT_BLUE, align=PP_ALIGN.CENTER, space_after=0)
    # contact card
    add_rounded_rect(s, 3.4, 4.05, 6.5, 1.45, WHITE, radius=0.08)
    add_text_box(s, "Belmont Council on Aging & Beech Street Center", 3.5, 4.18, 6.3, 0.4, font=TITLE_FONT,
                 size=15, color=NAVY, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "266 Beech Street, Belmont MA 02478", 3.5, 4.62, 6.3, 0.35, size=12.5, color=INK,
                 align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "(617) 993-2970  ·  www.beechstreetcenter.org", 3.5, 4.95, 6.3, 0.35, size=12.5,
                 color=TEAL, bold=True, align=PP_ALIGN.CENTER, space_after=0)
    add_text_box(s, "This needs assessment was produced by the Center for Social & Demographic Research "
                    "on Aging, UMass Boston Gerontology Institute.",
                 1.6, 5.75, 10.1, 0.5, size=10.5, color=SOFT_BLUE, align=PP_ALIGN.CENTER, line_spacing=1.1, space_after=0)
    add_text_box(s, "Coyle, C., Mazonson, N., & Somerville, C. (2025). Belmont Council on Aging: Planning for the Future.",
                 1.6, 6.25, 10.1, 0.4, size=10, color=(150, 170, 200), italic=True, align=PP_ALIGN.CENTER, space_after=0)
    add_rect(s, 0, SH - 0.1, SW, 0.1, GOLD)
    add_slide_number(s, 48)
    print("Slide 48: Closing / Thank You — OK")


# =========================================================================== #
# BUILD ORDER
# =========================================================================== #
def main():
    builders = [
        slide_01_title, slide_02_about, slide_03_toc,
        slide_04_divider, slide_05_population, slide_06_housing, slide_07_employment,
        slide_08_divider, slide_09_afford, slide_10_mods_repairs, slide_11_future_housing, slide_12_voice_financial,
        slide_13_divider, slide_14_driving, slide_15_barriers, slide_16_walkability, slide_17_voice_transport,
        slide_18_divider, slide_19_disability, slide_20_caregiving, slide_21_conditions_supports, slide_22_substance,
        slide_23_divider, slide_24_participation, slide_25_barriers, slide_26_facilitators, slide_27_priorities, slide_28_communication,
        slide_29_divider, slide_30_excluded, slide_31_social, slide_32_voice_belonging,
        slide_33_divider, slide_34_value, slide_35_concerns_bsc,
        slide_36_divider, slide_37_heatmap,
        slide_38_rec1, slide_39_rec2, slide_40_rec3, slide_41_rec4, slide_42_rec5, slide_43_rec6,
        slide_44_timeline, slide_45_numbers, slide_46_cta, slide_47_next_steps, slide_48_closing,
    ]
    for b in builders:
        b()

    out_dir = os.path.join(C.HERE, "Outputs")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "Belmont_COA_Needs_Assessment_2025.pptx")
    # also try the requested /mnt path if writable
    prs.save(out)
    print(f"\nSaved successfully -> {out}  ({len(prs.slides.__iter__.__self__._sldIdLst)} slides)")

if __name__ == "__main__":
    main()
