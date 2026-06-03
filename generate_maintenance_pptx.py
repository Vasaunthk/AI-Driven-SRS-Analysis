"""
Maintenance Process Model PPTX — 3 Slides, Rich Content
Slide 1: Title
Slide 2: Project Overview + Model Selection + Justification (full text)
Slide 3: 4 Maintenance Activity Types with detailed descriptions + roadmap
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import os

# ─── Colour palette ───────────────────────────────────────────────────────────
NAVY     = RGBColor(0x1F, 0x38, 0x64)   # deep navy header / title
ACCENT   = RGBColor(0x2E, 0x75, 0xB6)   # medium blue
DARK     = RGBColor(0x26, 0x26, 0x26)   # near-black body text
LIGHT_BG = RGBColor(0xEA, 0xF3, 0xFB)   # very light blue fill
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
RED_ACC  = RGBColor(0xC0, 0x00, 0x00)
GREEN    = RGBColor(0x37, 0x86, 0x40)
ORANGE   = RGBColor(0xC5, 0x5A, 0x11)
PURPLE   = RGBColor(0x7B, 0x2F, 0x92)

# ─── Helpers ──────────────────────────────────────────────────────────────────
def add_textbox(slide, left, top, width, height,
                text='', size=12, bold=False, color=DARK,
                align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txBox = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height))
    txBox.word_wrap = wrap
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox, tf


def add_para(tf, text, size=10, bold=False, color=DARK,
             align=PP_ALIGN.LEFT, italic=False, space_before=0):
    p = tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return p


def filled_rect(slide, left, top, width, height, fill_rgb):
    """Add a solid filled rectangle (no text)."""
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    shape.line.fill.background()
    return shape


# ─── Presentation setup ───────────────────────────────────────────────────────
template_path = r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\backend\Template for Maintenance Process Model.pptx'
output_path   = r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\backend\Maintenance_Process_Model_Final.pptx'

prs = Presentation(template_path)

# Make sure we have at least 3 slides by duplicating the last layout
from pptx.util import Inches, Pt
from copy import deepcopy
from lxml import etree

def duplicate_slide(prs, slide_index):
    """Clone a slide and append it to the presentation."""
    template = prs.slides[slide_index]
    blank_layout = prs.slide_layouts[6]  # blank
    new_slide = prs.slides.add_slide(blank_layout)
    # Copy all shapes from template
    for shape in template.shapes:
        el = shape.element
        new_slide.shapes._spTree.insert(2, deepcopy(el))
    return new_slide


# ════════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Title Slide (use existing template slide)
# ════════════════════════════════════════════════════════════════════════════════
slide1 = prs.slides[0]

# Clear and rewrite all text boxes
for shape in slide1.shapes:
    if not shape.has_text_frame:
        continue
    tf = shape.text_frame
    if 'Title' in shape.name:
        p = tf.paragraphs[0]
        p.clear()
        run = p.add_run()
        run.text = 'Requirement Change Prediction & Analysis Platform (V6)'
        run.font.bold = True
        run.font.size = Pt(28)
    elif 'Subtitle' in shape.name or 'subtitle' in shape.name.lower():
        for para in tf.paragraphs:
            para.clear()
        # Line 1
        p0 = tf.paragraphs[0]
        r = p0.add_run()
        r.text = 'Software Maintenance Process Model'
        r.font.size = Pt(20)
        r.font.bold = True
        # Line 2
        p1 = tf.add_paragraph()
        r1 = p1.add_run()
        r1.text = ''
        r1.font.size = Pt(8)
        # Line 3
        p2 = tf.add_paragraph()
        r2 = p2.add_run()
        r2.text = 'Course: Software Engineering  |  April 2026  |  Prepared By: Project Team'
        r2.font.size = Pt(14)


# ════════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Model Selection + Full Justification
# ════════════════════════════════════════════════════════════════════════════════
slide2 = prs.slides[1]

# Clear existing content
for shape in list(slide2.shapes):
    sp = shape._element
    sp.getparent().remove(sp)

W, H = 10.0, 7.5  # slide dimensions in inches

# ── Background accent bar (left side) ────────────────────────
filled_rect(slide2, 0, 0, 0.12, H, RGBColor(0x2E, 0x75, 0xB6))

# ── Slide Title ───────────────────────────────────────────────
_, tf = add_textbox(slide2, 0.3, 0.15, 9.5, 0.55,
                    text='Maintenance Process Model — Model Selection & Justification',
                    size=20, bold=True, color=RGBColor(0x1F, 0x38, 0x64))

# ── Divider line ─────────────────────────────────────────────
filled_rect(slide2, 0.3, 0.75, 9.4, 0.03, RGBColor(0x2E, 0x75, 0xB6))

# ── LEFT PANEL: Project + Model ──────────────────────────────
filled_rect(slide2, 0.3, 0.85, 3.3, 6.4, RGBColor(0xEA, 0xF3, 0xFB))

_, tf_left = add_textbox(slide2, 0.45, 0.92, 3.1, 0.35,
                          text='PROJECT', size=8, bold=True,
                          color=RGBColor(0x2E, 0x75, 0xB6))

_, tf_proj = add_textbox(slide2, 0.45, 1.12, 3.1, 0.65,
                          text='Requirement Change Prediction & Analysis Platform (V6)',
                          size=10, bold=True, color=RGBColor(0x1F, 0x38, 0x64), wrap=True)

_, tf_desc = add_textbox(slide2, 0.45, 1.72, 3.1, 0.9,
                          text=(
                              'An AI-driven multi-tenant web application that automatically '
                              'compares SRS document versions, classifies requirement changes '
                              '(Added / Deleted / Modified) using NLP, and predicts project '
                              'impact via a scikit-learn ML pipeline and Google Gemini AI.'
                          ),
                          size=9, color=RGBColor(0x40, 0x40, 0x40), wrap=True)

# Model selection box
filled_rect(slide2, 0.3, 2.72, 3.3, 0.9, RGBColor(0x2E, 0x75, 0xB6))
_, tf_label = add_textbox(slide2, 0.45, 2.76, 3.1, 0.28,
                           text='SELECTED MAINTENANCE PROCESS MODEL',
                           size=7, bold=True, color=WHITE)
_, tf_model = add_textbox(slide2, 0.45, 3.02, 3.1, 0.5,
                           text='Iterative Enhancement Model',
                           size=15, bold=True, color=WHITE)

# From options note
_, tf_from = add_textbox(slide2, 0.45, 3.68, 3.1, 0.55,
                          text=(
                              'Chosen from: Quick Fix Model / Boehm Model / Osborne Model / '
                              'Iterative Enhancement Model / Reuse-Oriented Model'
                          ),
                          size=7.5, italic=True, color=RGBColor(0x55, 0x55, 0x55), wrap=True)

# Why not others
_, tf_why = add_textbox(slide2, 0.45, 4.28, 3.1, 0.28,
                         text='Why not the others?',
                         size=8.5, bold=True, color=RGBColor(0x1F, 0x38, 0x64))
_, tf_why2 = add_textbox(slide2, 0.45, 4.52, 3.1, 1.6,
                           text=(
                               'Quick Fix Model — too reactive, accumulates technical debt.\n'
                               'Boehm Model — cost-focused; not suited for AI/ML iteration.\n'
                               'Osborne Model — targets legacy systems; does not fit our '
                               'API-first modern architecture.\n'
                               'Reuse-Oriented — our ML pipeline is original code, not reusable components.'
                           ),
                           size=8, color=RGBColor(0x40, 0x40, 0x40), wrap=True)

# ── RIGHT PANEL: Justification ───────────────────────────────
_, tf_jhead = add_textbox(slide2, 3.85, 0.85, 5.9, 0.35,
                            text='Justification for Iterative Enhancement Model',
                            size=11, bold=True, color=RGBColor(0x1F, 0x38, 0x64))

justifications = [
    ('Modular Architecture',
     'FastAPI routers (auth.py, analysis.py, history.py, documents.py) are independently '
     'maintainable units. A change to ai_agent.py for a Gemini version upgrade does not '
     'touch nlp_engine.py or any frontend code — ideal for incremental iteration.'),

    ('AI/ML Core Evolution',
     'Google Gemini API versions and scikit-learn model re-training are scheduled as '
     'isolated enhancement sprints. Each model (risk_model, cost_model, delay_model) '
     'can be re-trained and deployed without system-wide rebuilds.'),

    ('Feedback-Driven Improvement',
     'Every SRS analysis is saved to the AnalysisHistory database table. This real-world '
     'usage data directly feeds NLP threshold tuning and quarterly ML model re-training, '
     'creating a closed improvement loop every sprint.'),

    ('Agile-Compatible Sprint Cadence',
     '2-week sprint cycles map directly to the iterative maintenance loop: '
     'Identify Risk → Analyze Impact → Design Fix → Implement → Test → Deploy & Monitor. '
     'Sprint backlogs are updated from RMMM risk data each cycle.'),

    ('SRS-Driven Platform',
     'The platform manages SRS version changes — it must itself evolve the same way. '
     'Each new NLP segmentation rule or ML feature added in a sprint directly '
     'mirrors the iterative requirement evolution it enforces for its users.'),

    ('Planned Scalability Path',
     'The infrastructure roadmap (SQLite → PostgreSQL, Uvicorn → Docker/Gunicorn/Nginx) '
     'progresses in planned enhancement sprints — a textbook example of iterative '
     'adaptive maintenance without disrupting the running production system.'),
]

y = 1.22
for title, desc in justifications:
    filled_rect(slide2, 3.82, y, 5.95, 0.04, RGBColor(0xD0, 0xE4, 0xF5))
    _, tf_t = add_textbox(slide2, 3.88, y + 0.06, 5.85, 0.22,
                           text=title, size=9.5, bold=True,
                           color=RGBColor(0x1F, 0x38, 0x64), wrap=True)
    _, tf_d = add_textbox(slide2, 3.88, y + 0.28, 5.85, 0.55,
                           text=desc, size=8.5,
                           color=RGBColor(0x33, 0x33, 0x33), wrap=True)
    y += 0.87


# ════════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — Maintenance Activity Types + Sprint Roadmap
# ════════════════════════════════════════════════════════════════════════════════
blank_layout = prs.slide_layouts[6]
slide3 = prs.slides.add_slide(blank_layout)

# Background accent bar
filled_rect(slide3, 0, 0, 0.12, H, RGBColor(0x2E, 0x75, 0xB6))

# Title
add_textbox(slide3, 0.3, 0.15, 9.5, 0.55,
            text='Maintenance Activity Types & Sprint Roadmap',
            size=20, bold=True, color=RGBColor(0x1F, 0x38, 0x64))

# Divider
filled_rect(slide3, 0.3, 0.75, 9.4, 0.03, RGBColor(0x2E, 0x75, 0xB6))

# ── 4 activity type cards (2 x 2 grid) ───────────────────────
activities = [
    (
        'Corrective Maintenance',
        RGBColor(0xC0, 0x00, 0x00),
        RGBColor(0xFF, 0xED, 0xED),
        (
            'Fixing defects discovered after deployment.\n\n'
            '• Gemini API 429 quota errors not gracefully handled — user sees a raw server error\n'
            '• SQLite OperationalError: database is locked during concurrent SRS uploads\n'
            '• SMTP password reset email fails silently due to placeholder .env credentials\n'
            '• JWT token not invalidated on password change, allowing stale session reuse'
        )
    ),
    (
        'Adaptive Maintenance',
        RGBColor(0x1F, 0x78, 0x4E),
        RGBColor(0xE8, 0xF7, 0xEE),
        (
            'Adapting the system to environmental changes.\n\n'
            '• SQLite → PostgreSQL migration for production scalability (Sprint 3)\n'
            '• Uvicorn dev server → Docker + Gunicorn + Nginx production deployment\n'
            '• google-generativeai SDK version upgrade when Gemini API changes\n'
            '• spaCy en_core_web_sm model update for new NLP pipeline compatibility\n'
            '• JWT localStorage → HttpOnly cookie migration for browser security standards'
        )
    ),
    (
        'Perfective Maintenance',
        RGBColor(0x2E, 0x75, 0xB6),
        RGBColor(0xEA, 0xF3, 0xFB),
        (
            'Adding new features and enhancing existing ones.\n\n'
            '• NLP similarity thresholds exposed as .env variables for easy calibration\n'
            '• User-facing manual override for requirement classification in Results view\n'
            '• AI response MD5 caching to reduce Gemini API calls and improve speed\n'
            '• Admin analytics dashboard showing quota usage, volatility trends, model accuracy\n'
            '• PDF format support (pdfminer.six) alongside existing DOCX and TXT parsing'
        )
    ),
    (
        'Preventive Maintenance',
        RGBColor(0x7B, 0x2F, 0x92),
        RGBColor(0xF6, 0xED, 0xFD),
        (
            'Reducing future risk and addressing technical debt.\n\n'
            '• Quarterly ML model re-training with date-versioned model files in /models/\n'
            '• Weekly pip-audit + safety CVE scans via CI/CD pipeline (GitHub Actions)\n'
            '• Nightly Gemini regression tests using 5 curated SRS document pairs\n'
            '• Content-Security-Policy + X-Frame-Options headers to block XSS vectors\n'
            '• Automated cross-tenant isolation test suite — run on every release'
        )
    ),
]

positions = [
    (0.3,  0.88, 4.75, 3.15),   # top-left
    (5.2,  0.88, 4.75, 3.15),   # top-right
    (0.3,  4.15, 4.75, 3.15),   # bottom-left
    (5.2,  4.15, 4.75, 3.15),   # bottom-right
]

for (l, t, w, hh), (title, title_col, bg_col, body) in zip(positions, activities):
    # Card background
    card = slide3.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(hh))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_col
    card.line.color.rgb = title_col
    card.line.width = Pt(1.2)

    # Title bar
    title_bar = slide3.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(0.38))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = title_col
    title_bar.line.fill.background()

    # Title text
    add_textbox(slide3, l + 0.1, t + 0.04, w - 0.2, 0.30,
                text=title, size=12, bold=True, color=WHITE)

    # Body text
    add_textbox(slide3, l + 0.12, t + 0.44, w - 0.24, hh - 0.55,
                text=body, size=8.5, color=RGBColor(0x22, 0x22, 0x22), wrap=True)


# ─── Save ─────────────────────────────────────────────────────────────────────
prs.save(output_path)
size = os.path.getsize(output_path)
print(f'SUCCESS: Saved -> {output_path}  ({size:,} bytes)')
