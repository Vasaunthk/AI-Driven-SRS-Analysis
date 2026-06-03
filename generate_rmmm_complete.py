"""
RMMM Plan — Previous Version (9-Section Format)
Reverts to: Risk Register (1-10 scale), Mitigation, Monitoring, RIS, Contingency, Roles, Schedule, Glossary
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def cp(para, sb=0, sa=2, ls=13):
    pf = para.paragraph_format
    pf.space_before = Pt(sb)
    pf.space_after  = Pt(sa)
    pf.line_spacing = Pt(ls)


def heading(doc, text, level=1, sb=6, sa=2):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    cp(p, sb, sa)
    return p


def body(doc, text, sb=0, sa=3):
    p = doc.add_paragraph(text)
    for run in p.runs:
        run.font.size = Pt(10)
    cp(p, sb, sa)
    return p


def bullet(doc, text, sb=0, sa=1):
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(text).font.size = Pt(10)
    cp(p, sb, sa)
    return p


def make_header(table, headers, bg='2E4057'):
    row = table.rows[0]
    for i, h in enumerate(headers):
        c = row.cells[i]
        c.text = ''
        set_cell_bg(c, bg)
        run = c.paragraphs[0].add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.size = Pt(9)
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp(c.paragraphs[0], 2, 2)


def ctext(cell, text, size=9, bold=False, center=False, bg=None):
    if bg:
        set_cell_bg(cell, bg)
    cell.text = text
    for run in cell.paragraphs[0].runs:
        run.font.size = Pt(size)
        run.bold = bold
    if center:
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp(cell.paragraphs[0], 1, 1)


def ris_row(table, label, value):
    row = table.add_row()
    lc, vc = row.cells[0], row.cells[1]
    set_cell_bg(lc, 'EAF0FB')
    lc.text = label
    for run in lc.paragraphs[0].runs:
        run.bold = True; run.font.size = Pt(9)
    cp(lc.paragraphs[0], 1, 1)
    if isinstance(value, list):
        vc.text = ''
        for item in value:
            p = vc.add_paragraph(style='List Bullet')
            p.add_run(item).font.size = Pt(9)
            cp(p, 0, 1)
    else:
        vc.text = str(value)
        for run in vc.paragraphs[0].runs:
            run.font.size = Pt(9)
        cp(vc.paragraphs[0], 1, 1)


# ── Document setup ─────────────────────────────────────────────────────────────
doc = Document()

for sname in ['Normal', 'List Bullet']:
    try:
        s = doc.styles[sname]
        s.paragraph_format.space_before = Pt(0)
        s.paragraph_format.space_after  = Pt(3)
        s.paragraph_format.line_spacing = Pt(13)
        s.font.size = Pt(10)
    except Exception:
        pass

for i in range(1, 5):
    try:
        hs = doc.styles[f'Heading {i}']
        hs.paragraph_format.space_before = Pt(6)
        hs.paragraph_format.space_after  = Pt(2)
        hs.paragraph_format.line_spacing = Pt(14)
    except Exception:
        pass

sec = doc.sections[0]
sec.page_width    = Inches(8.5)
sec.page_height   = Inches(11)
sec.left_margin   = Inches(0.9)
sec.right_margin  = Inches(0.9)
sec.top_margin    = Inches(0.8)
sec.bottom_margin = Inches(0.8)

# ══ COVER ═════════════════════════════════════════════════════════════════════
tp = doc.add_heading('RISK MITIGATION, MONITORING AND MANAGEMENT PLAN', level=1)
tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cp(tp, 0, 2)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Requirement Change Prediction & Analysis Platform (V6)')
r.bold = True; r.font.size = Pt(13)
cp(sub, 2, 2)

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
for line in ['Document Version: 1.0', 'Date: April 14, 2026',
             'Classification: Internal / Academic',
             'Prepared By: Project Team — Requirement Change Analysis Platform']:
    info.add_run(line + '\n').font.size = Pt(10)
cp(info, 4, 0)
doc.add_page_break()

# ══ 1. INTRODUCTION ═══════════════════════════════════════════════════════════
heading(doc, '1. Introduction', 1, sb=0)
body(doc,
     'This Risk Mitigation, Monitoring, and Management (RMMM) Plan documents the identified '
     'risks for the Requirement Change Prediction and Analysis Platform (V6) — an AI-driven, '
     'multi-tenant web application that compares SRS documents across versions, classifies '
     'changes (Added, Deleted, Modified), and predicts project impact metrics (Risk Level, '
     'Volatility, Cost Increase, Sprint Delay). Stack: FastAPI, Vanilla JS SPA, Google Gemini '
     '2.5 Flash, spaCy + TF-IDF NLP, scikit-learn ML, SQLite/PostgreSQL, JWT auth.')

heading(doc, '1.1  Purpose', 2)
body(doc, 'This document aims to:')
bullet(doc, 'Identify, categorize, and prioritize all technical, business, and process risks.')
bullet(doc, 'Define mitigation strategies to reduce the likelihood or impact of each risk.')
bullet(doc, 'Establish monitoring protocols for early warning of risk materialization.')
bullet(doc, 'Define contingency plans to guide the team when a risk is realized.')

heading(doc, '1.2  Scope', 2)
body(doc,
     'Covers all phases: development, testing, integration, deployment, and maintenance. '
     'Applies to the backend (FastAPI/Python), frontend (Vanilla JS SPA), AI/ML layer '
     '(Gemini, spaCy, scikit-learn), and infrastructure (SQLite → PostgreSQL, Docker, Nginx).')

heading(doc, '1.3  Risk Categories', 2)
cat_rows = [
    ('CATEGORY', 'DESCRIPTION'),
    ('TE – Technology Environment', 'Risks from AI/ML APIs, third-party libraries, infrastructure, and deployment technology.'),
    ('DE – Development Environment', 'Risks from development tools, NLP model accuracy, and testing frameworks.'),
    ('PS – Project Size & Complexity', 'Risks driven by architecture complexity, ML pipeline depth, and multi-tenancy.'),
    ('BU – Business Impact', 'Risks affecting stakeholder value, user adoption, or academic evaluation outcomes.'),
    ('CU – Customer / User Uncertainty', 'Risks from unclear/changing requirements and end-user interaction with AI outputs.'),
]
cat_tbl = doc.add_table(rows=len(cat_rows), cols=2)
cat_tbl.style = 'Table Grid'
for i, (code, desc) in enumerate(cat_rows):
    ctext(cat_tbl.rows[i].cells[0], code, size=9, bold=(i==0))
    ctext(cat_tbl.rows[i].cells[1], desc, size=9, bold=(i==0))
    if i == 0:
        set_cell_bg(cat_tbl.rows[i].cells[0], '2E4057')
        set_cell_bg(cat_tbl.rows[i].cells[1], '2E4057')
        cat_tbl.rows[i].cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
        cat_tbl.rows[i].cells[1].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
doc.add_page_break()

# ══ 2. RISK REGISTER ══════════════════════════════════════════════════════════
heading(doc, '2. Risk Register (Risk Table)', 1, sb=0)
body(doc,
     'All identified risks ranked by Exposure = Probability × Impact (1–10 each). '
     'Exposure ≥ 42 = HIGH. Color: RED = HIGH, YELLOW = MEDIUM, GREEN = LOW.')

risk_headers = ['ID', 'Risk Description', 'Cat.', 'Prob.\n(1–10)', 'Impact\n(1–10)', 'Exposure\n(P×I)', 'Priority']
risks = [
    ('R-01','Gemini AI Hallucination — misleading/incorrect AI insights cause wrong risk guidance.','TE','7','9','63','HIGH'),
    ('R-02','Gemini API Quota Exhaustion — free-tier daily limit exceeded; all AI insights blocked.','TE','6','8','48','HIGH'),
    ('R-05','SQLite Concurrency — file-locking fails under concurrent multi-user write load.','PS','7','7','49','HIGH'),
    ('R-04','ML Model Drift — scikit-learn risk/cost/delay models become inaccurate over time.','DE','6','7','42','HIGH'),
    ('R-03','NLP Segmentation Failure — spaCy fails to split SRS docs into valid requirement sentences.','DE','5','8','40','HIGH'),
    ('R-09','Similarity Misclassification — TF-IDF threshold mis-categorizes Modified requirements.','DE','6','6','36','MEDIUM'),
    ('R-06','JWT Token XSS Exposure — localStorage JWT vulnerable to cross-site scripting theft.','TE','4','9','36','MEDIUM'),
    ('R-12','Scope Creep — stakeholder requests AI features beyond current sprint capacity.','CU','6','6','36','MEDIUM'),
    ('R-14','Data Privacy Violation — user SRS records exposed due to broken tenant isolation.','BU','3','10','30','MEDIUM'),
    ('R-11','Deployment Failure — Docker/Gunicorn/Nginx misconfiguration causes service outage.','PS','4','7','28','MEDIUM'),
    ('R-07','SMTP Email Failure — password reset email not delivered; SMTP credentials misconfigured.','TE','5','5','25','MEDIUM'),
    ('R-10','Frontend State Leak — auth data persists in SPA DOM after logout (ghost data).','TE','3','8','24','MEDIUM'),
    ('R-08','SRS Parsing Failure — uploaded DOCX/PDF cannot be parsed due to unusual formatting.','DE','5','7','35','MEDIUM'),
    ('R-13','Team Knowledge Gap — unfamiliarity with FastAPI async patterns or spaCy internals.','BU','4','5','20','LOW'),
    ('R-15','Dependency Obsolescence — spaCy/google-generativeai/SQLAlchemy release breaking changes.','TE','3','5','15','LOW'),
]
pc = {'HIGH': 'FFDEDE', 'MEDIUM': 'FFF9DE', 'LOW': 'DEFFDE'}
rt = doc.add_table(rows=len(risks)+1, cols=7)
rt.style = 'Table Grid'
rt.alignment = WD_TABLE_ALIGNMENT.CENTER
make_header(rt, risk_headers)
for ri, (rid,rdesc,rcat,rp,rim,rex,rpri) in enumerate(risks, 1):
    row = rt.rows[ri]
    vals = [rid,rdesc,rcat,rp,rim,rex,rpri]
    for ci, val in enumerate(vals):
        cell = row.cells[ci]
        cell.text = val
        for run in cell.paragraphs[0].runs:
            run.font.size = Pt(8)
            if ci == 6: run.bold = True
        if ci in (0,2,3,4,5,6):
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        if ci == 6:
            set_cell_bg(cell, pc.get(rpri,'FFFFFF'))
        cp(cell.paragraphs[0], 1, 1)
doc.add_page_break()

# ══ 3. RISK MITIGATION STRATEGIES ════════════════════════════════════════════
heading(doc, '3. Risk Mitigation Strategies', 1, sb=0)
body(doc, 'Proactive steps taken before each risk materializes, grouped by risk ID.')

mitigations = [
    ('R-01','AI/LLM Inaccuracy — Gemini Hallucination',[
        'Validate Gemini output length (>100 chars) and reject responses with error keywords.',
        'Implement a rule-based fallback insight generator activated when Gemini output fails validation.',
        'Apply human review gate: analyses with Volatility >60% require team sign-off.',
        'Run nightly regression tests using curated SRS document pairs to detect prompt drift.',
        'Apply category-based prompt tuning: high-change-count SRS pairs use a different prompt template.',
    ]),
    ('R-02','API Quota Exhaustion',[
        'Enforce per-user daily AI call limits tracked via a database counter column.',
        'Cache Gemini responses for identical change metric sets using MD5 hash key.',
        'Apply exponential back-off retry logic in ai_agent.py (up to 3 retries: 1s / 2s / 4s).',
        'Monitor daily API quota consumption; alert team at 80% utilization.',
        'Evaluate Gemini paid-tier upgrade at 20+ daily active users.',
    ]),
    ('R-03','NLP Segmentation Failure',[
        'Dual-strategy segmentation: spaCy sentencizer primary; period/newline delimiter fallback.',
        'Pre-process SRS text to strip headers, table artifacts, and whitespace noise before NLP.',
        'Validate: if segment count <3 for a document >200 words, alert user to re-upload as TXT.',
        'Maintain blank spaCy model with sentencizer pipe for environments where en_core_web_sm fails.',
    ]),
    ('R-04','ML Model Drift',[
        'Re-train scikit-learn risk, cost, delay, and module models quarterly; date-stamp files.',
        'Monitor prediction distributions monthly: alert if risk_level distribution shifts >15%.',
        'Store raw feature vectors in the database for retrospective re-training.',
        'Implement model versioning in /models/ with automatic rollback on failure.',
    ]),
    ('R-05','Database Scalability',[
        'Activate SQLite WAL mode immediately: PRAGMA journal_mode=WAL in database.py.',
        'Execute PostgreSQL migration before onboarding 50 concurrent users.',
        'Configure SQLAlchemy connection pooling: pool_size=10, max_overflow=20.',
        'Apply read replicas for /api/history/ GET queries to cut write contention.',
    ]),
    ('R-06','JWT Token Exposure',[
        'Add Content-Security-Policy and X-Frame-Options headers at FastAPI middleware level.',
        'Migrate JWT from localStorage to HttpOnly cookies in the next security sprint.',
        'Set JWT expiry to 24 hours; implement a token refresh endpoint.',
        'Monitor for >10 auth failures/hour from a single IP as a brute-force indicator.',
    ]),
    ('R-07','SMTP Email Failure',[
        'Pre-flight SMTP connectivity test on app startup; log a critical warning if unreachable.',
        'Configure SendGrid API as a fallback transactional email delivery route.',
    ]),
    ('R-08','SRS Document Parsing Failure',[
        'Support DOCX (python-docx), PDF (pdfminer.six), and plain TXT in documents.py.',
        'Surface actionable user error if extraction returns <50 characters from any document.',
        'Sanitize filenames and enforce a 10 MB upload size limit.',
    ]),
    ('R-09','Similarity Threshold Misclassification',[
        'Expose MODIFIED_THRESHOLD (default 0.5) and IDENTICAL_THRESHOLD (default 0.99) as .env variables.',
        'Allow users to manually override requirement classification in the Results view.',
        'Use misclassification reports to tune thresholds during quarterly model reviews.',
    ]),
    ('R-10','SPA Frontend State Leak',[
        'The logout() function already performs full DOM scrubbing and localStorage clearance — preserve unconditionally.',
        'Add a 30-minute inactivity auto-timeout that triggers logout() programmatically.',
        'Per-release frontend regression test verifying zero data persists after logout.',
    ]),
    ('R-12','Scope Creep',[
        'Strict product backlog managed by the Scrum Master; new features require explicit sprint planning approval.',
        'Apply MoSCoW prioritization (Must/Should/Could/Won\'t) to all feature requests.',
        'Alert when sprint backlog grows >20% mid-sprint; trigger scope negotiation session.',
    ]),
    ('R-14','Data Privacy Violation',[
        'Enforce user_id filter on EVERY AnalysisHistory query — no unscoped access permitted.',
        'Automated integration tests verify User A cannot read User B\'s history records, run per release.',
        'Cascade Delete on account termination permanently erases all associated records.',
        'Quarterly privacy audit reviewing all API endpoints for tenant isolation compliance.',
    ]),
    ('R-15','Dependency Obsolescence',[
        'Pin all dependency versions in requirements.txt; document minimum tested versions.',
        'Run weekly pip-audit / safety CVE scans via CI/CD pipeline.',
        'Subscribe to security advisories for spaCy, SQLAlchemy, and google-generativeai.',
    ]),
]

for rid, rname, mits in mitigations:
    p = doc.add_paragraph()
    run = p.add_run(f'{rid} — {rname}')
    run.bold = True; run.font.size = Pt(10)
    cp(p, 4, 1)
    for m in mits:
        bullet(doc, m)
doc.add_page_break()

# ══ 4. RISK MONITORING PLAN ═══════════════════════════════════════════════════
heading(doc, '4. Risk Monitoring Plan', 1, sb=0)
body(doc, 'Each risk has a designated monitoring indicator, alert threshold, owner, and review frequency.')

mon_headers = ['Risk ID','Monitoring Indicator','Alert Threshold / Trigger','Responsible','Frequency']
monitoring = [
    ('R-01','Gemini insight text length & content quality','Response <50 chars OR contains error keyword','Backend Dev','Per Analysis'),
    ('R-02','Daily API call count vs. quota budget','>80% of daily Gemini quota consumed','Backend Dev','Daily'),
    ('R-03','NLP segment count per uploaded document','<3 segments from document >200 words','NLP Dev','Per Analysis'),
    ('R-04','ML risk label distribution across predictions','Distribution shifts >15% from training baseline','ML Engineer','Monthly'),
    ('R-05','SQLite query latency & OperationalError log rate','Avg query >500ms OR any lock error','DevOps','Daily'),
    ('R-06','Auth failure rate & CORS anomalies','>10 auth failures/hour from single IP','Security Lead','Continuous'),
    ('R-07','SMTP email delivery success rate','Email failure rate >5% of send attempts','Backend Dev','Weekly'),
    ('R-08','SRS extraction success rate','Extraction failure rate >5% of uploads','Backend Dev','Weekly'),
    ('R-09','Cosine similarity score distribution','Avg similarity for Modified drops below 0.55','NLP Dev','Monthly'),
    ('R-10','SPA DOM state persistence post-logout','Ghost data detected by UI test after logout','Frontend Dev','Per Release'),
    ('R-11','Docker container restart count & uptime','Container restarts >2 in 24 hours','DevOps','Daily'),
    ('R-12','Sprint backlog growth vs. sprint velocity','Backlog grows >20% within a single sprint','Scrum Master','Per Sprint'),
    ('R-14','Cross-tenant query audit log','Any response returns records not owned by active user_id','Security Lead','Per Release'),
    ('R-15','Python dependency CVE scan results','Any library with CVE severity >= HIGH detected','DevOps','Weekly'),
]
mt = doc.add_table(rows=len(monitoring)+1, cols=5)
mt.style = 'Table Grid'
mt.alignment = WD_TABLE_ALIGNMENT.CENTER
make_header(mt, mon_headers)
for ri, row_data in enumerate(monitoring, 1):
    row = mt.rows[ri]
    for ci, val in enumerate(row_data):
        cell = row.cells[ci]
        cell.text = val
        for run in cell.paragraphs[0].runs:
            run.font.size = Pt(8)
        if ci == 0:
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp(cell.paragraphs[0], 1, 1)
doc.add_page_break()

# ══ 5. RISK INFORMATION SHEETS ════════════════════════════════════════════════
heading(doc, '5. Risk Information Sheets (RIS)', 1, sb=0)
body(doc, 'Full RIS profiles for the three highest-priority risks: R-01, R-02, and R-05.')

ris_risks = [
    {
        'id':'R-01','name':'AI/LLM Inaccuracy — Gemini Model Hallucination',
        'category':'TE (Technology Environment)',
        'probability':'7 / 10','impact':'9 / 10','exposure':'63 — CRITICAL',
        'description':(
            'Gemini 2.5 Flash (ai_agent.py) may generate hallucinated, misleading, or irrelevant '
            'strategic insights, especially for edge-case inputs (0 changes across all categories) '
            'or when the model version changes and prompt alignment is lost.'
        ),
        'affected':['ai_agent.py → AIAgent.generate_insights()',
                    'POST /api/analysis/ → ai_insights response field',
                    'Frontend Results page → aiInsightText display element'],
        'symptoms':['Insight text shorter than 2 sentences or containing generic filler phrases.',
                    'Insight narrative contradicts the actual NLP-detected change counts.',
                    'Response contains Python error text instead of narrative prose.'],
        'mitigation':(
            'Validate Gemini output (length >100 chars, no error keywords). Implement prompt '
            'category tuning. Add nightly regression tests with curated SRS pairs. Maintain '
            'rule-based fallback insight generator as a safety net.'
        ),
        'monitoring':(
            'Log all Gemini response lengths to backend_log.txt. Alert the dev team if average '
            'response length drops below 80 characters over 10 consecutive analyses.'
        ),
        'contingency':(
            '(1) Disable AI Insights section on Results page temporarily. '
            '(2) Activate rule-based fallback template. '
            '(3) Show user banner: "AI Insights under maintenance; results unaffected." '
            '(4) Inspect API key, model version, and prompt alignment before re-enabling.'
        ),
    },
    {
        'id':'R-02','name':'Gemini API Quota Exhaustion',
        'category':'TE (Technology Environment)',
        'probability':'6 / 10','impact':'8 / 10','exposure':'48 — HIGH',
        'description':(
            'Gemini free-tier daily call limits can be exhausted during peak usage, returning '
            'HTTP 429 errors and blocking all AI insight generation for all users. A single '
            'shared GEMINI_API_KEY in .env amplifies this risk.'
        ),
        'affected':['ai_agent.py → APIError / 429 error handling block',
                    'POST /api/analysis/ → 500 error propagation to frontend',
                    'All platform users sharing the single GEMINI_API_KEY in .env'],
        'symptoms':['HTTP 429 Too Many Requests returned from Gemini API.',
                    'Analysis results display: "Error communicating with AI provider: 429".',
                    'Backend logs show quota_exceeded or RESOURCE_EXHAUSTED errors.'],
        'mitigation':(
            'Per-user daily call limits tracked in DB. MD5-hash-based response caching. '
            'Exponential back-off retry (3 retries). Daily quota alert at 80% consumption. '
            'Upgrade to paid Gemini tier at 20+ DAU.'
        ),
        'monitoring':(
            'Track daily_api_calls counter per user in the database. Log every 429 response '
            'with timestamp. Build admin dashboard widget showing daily quota %.'
        ),
        'contingency':(
            '(1) Switch all new analyses to mock insight mode automatically. '
            '(2) Show user banner: "AI Insights temporarily limited; metrics unaffected." '
            '(3) Flush response cache to free stale entries. '
            '(4) Deploy secondary API key via key rotation if paid plan activated.'
        ),
    },
    {
        'id':'R-05','name':'Database Scalability — SQLite Concurrency Limitations',
        'category':'PS (Project Size & Complexity)',
        'probability':'7 / 10','impact':'7 / 10','exposure':'49 — HIGH',
        'description':(
            'File-based SQLite (srs_db.sqlite) does not support concurrent write operations. '
            'Multiple simultaneous analysis requests cause table-locking errors, dropped '
            'connections, and potential data loss. Documented in Project Roadmap Section 3.'
        ),
        'affected':['backend/srs_db.sqlite — file-based database',
                    'app/database.py — SQLAlchemy engine and session factory',
                    'All API endpoints using Depends(get_db) dependency injection'],
        'symptoms':['OperationalError: database is locked — raised on concurrent writes.',
                    'Intermittent HTTP 500 errors during multiple simultaneous /analyze_files uploads.',
                    'AnalysisHistory records silently failing to save (missing history entries).'],
        'mitigation':(
            'Enable WAL mode in database.py immediately. Configure SQLAlchemy pool_size=10, '
            'max_overflow=20. Execute PostgreSQL migration before 50 concurrent users. '
            'Apply read replicas for high-volume /history/ GET queries.'
        ),
        'monitoring':(
            'Log all DB write durations via SQLAlchemy event listeners. Alert immediately on '
            'any OperationalError in db_session context. Alert when daily analysis '
            'count exceeds 100 on the SQLite build.'
        ),
        'contingency':(
            '(1) Display maintenance banner on SQLite lock detection. '
            '(2) Serialize conflicting writes via asyncio.Queue. '
            '(3) Execute emergency PostgreSQL migration script. '
            '(4) Restore history from most recent SQLite backup; verify integrity before reopening.'
        ),
    },
]

for ris in ris_risks:
    heading(doc, f"RIS {ris['id']}: {ris['name']}", 2, sb=8, sa=2)
    rt2 = doc.add_table(rows=0, cols=2)
    rt2.style = 'Table Grid'
    ris_row(rt2, 'Risk ID',            ris['id'])
    ris_row(rt2, 'Risk Name',          ris['name'])
    ris_row(rt2, 'Category',           ris['category'])
    ris_row(rt2, 'Probability (1–10)', ris['probability'])
    ris_row(rt2, 'Impact (1–10)',      ris['impact'])
    ris_row(rt2, 'Exposure Score',     ris['exposure'])
    ris_row(rt2, 'Description',        ris['description'])
    ris_row(rt2, 'Affected Components',ris['affected'])
    ris_row(rt2, 'Symptoms / Indicators', ris['symptoms'])
    ris_row(rt2, 'Mitigation Strategy',ris['mitigation'])
    ris_row(rt2, 'Monitoring Strategy',ris['monitoring'])
    ris_row(rt2, 'Contingency Plan',   ris['contingency'])
doc.add_page_break()

# ══ 6. CONTINGENCY RESPONSE MATRIX ═══════════════════════════════════════════
heading(doc, '6. Contingency Planning — Response Matrix', 1, sb=0)
body(doc, 'Consolidated contingency response matrix for all HIGH and MEDIUM priority risks.')

cont_headers = ['Risk ID','Trigger Event','Immediate Response Action','Recovery Target']
contingencies = [
    ('R-01','Insight text malformed / <50 chars / contradicts metrics','Activate fallback; display maintenance banner; notify dev team','<15 min'),
    ('R-02','HTTP 429 from Gemini API','Switch to mock insight mode; show user banner; log quota event','<30 min'),
    ('R-03','NLP segment count <3 for non-trivial SRS doc','Alert user to re-upload as TXT; activate period-delimiter fallback','<5 min'),
    ('R-04','"Unknown" risk label for >20% of inputs','Roll back to previous model version; trigger emergency re-training','<4 hrs'),
    ('R-05','OperationalError: database is locked in production','Enable WAL; serialize writes via asyncio queue; begin PostgreSQL migration','<2 hrs'),
    ('R-06','Suspected JWT theft / abnormal account access','Invalidate all tokens; force re-login; rotate JWT_SECRET','<30 min'),
    ('R-07','Password reset email fails (SMTP error logged)','Switch to SendGrid backup; inform user in UI to retry','<1 hr'),
    ('R-08','SRS extraction returns <50 characters','Surface actionable error; suggest TXT format; log anomaly','<5 min'),
    ('R-09','High false-positive rate in Modified classification','Lower MODIFIED_THRESHOLD via .env; notify NLP dev; enable manual override','<1 sprint'),
    ('R-10','Ghost data detected post-logout in regression test','Block release; fix logout() state scrubbing; add to CI pipeline','<1 sprint'),
    ('R-11','Docker container restart loop detected','Roll back to previous Docker image; inspect logs; hotfix and redeploy','<2 hrs'),
    ('R-14','Cross-tenant data exposed in any API response','Take endpoint offline; audit all queries; notify users; run post-mortem','<1 hr'),
]
ct = doc.add_table(rows=len(contingencies)+1, cols=4)
ct.style = 'Table Grid'
ct.alignment = WD_TABLE_ALIGNMENT.CENTER
make_header(ct, cont_headers)
for ri, rd in enumerate(contingencies, 1):
    row = ct.rows[ri]
    for ci, val in enumerate(rd):
        cell = row.cells[ci]
        cell.text = val
        for run in cell.paragraphs[0].runs:
            run.font.size = Pt(8)
        if ci == 0:
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp(cell.paragraphs[0], 1, 1)
doc.add_page_break()

# ══ 7. ROLES & RESPONSIBILITIES ════════════════════════════════════════════════
heading(doc, '7. Risk Management Roles and Responsibilities', 1, sb=0)
rt3 = doc.add_table(rows=0, cols=3)
rt3.style = 'Table Grid'
rh = rt3.add_row()
for i, h in enumerate(['Role','Risk Management Responsibilities','Assigned To']):
    c = rh.cells[i]
    c.text = ''
    set_cell_bg(c, '2E4057')
    run = c.paragraphs[0].add_run(h)
    run.bold = True; run.font.color.rgb = RGBColor(0xFF,0xFF,0xFF); run.font.size = Pt(9)
    c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp(c.paragraphs[0], 2, 2)

roles = [
    ('Risk Manager / Scrum Master',
     'Maintains RMMM plan. Facilitates sprint risk reviews. Escalates critical risks. Manages scope creep (R-12).',
     'Project Lead'),
    ('Backend Developer',
     'Monitors API latency, JWT security, SMTP service health. Mitigates: R-01, R-02, R-07, R-08.',
     'Backend Dev'),
    ('ML / NLP Engineer',
     'Monitors ML model drift and NLP segmentation accuracy monthly. Runs quarterly re-training. Owns R-03, R-04, R-09.',
     'AI/ML Dev'),
    ('Frontend Developer',
     'Monitors SPA state integrity post-logout. Runs ghost data regression tests per release. Owns R-10.',
     'Frontend Dev'),
    ('DevOps Engineer',
     'Monitors Docker health, DB performance, CI/CD pipeline, dependency scans. Owns R-05, R-11, R-15.',
     'DevOps'),
    ('Security Lead',
     'Cross-tenant data isolation audits, JWT security reviews, auth failure monitoring. Owns R-06, R-14.',
     'Security Reviewer'),
]
for role, resp, assigned in roles:
    row = rt3.add_row()
    ctext(row.cells[0], role, size=9, bold=True)
    ctext(row.cells[1], resp, size=9)
    ctext(row.cells[2], assigned, size=9)

# ══ 8. RISK REVIEW SCHEDULE ════════════════════════════════════════════════════
heading(doc, '8. Risk Review Schedule', 1, sb=8)
rt4 = doc.add_table(rows=0, cols=3)
rt4.style = 'Table Grid'
sh = rt4.add_row()
for i, h in enumerate(['Review Type','Frequency','Participants']):
    c = sh.cells[i]
    c.text = ''
    set_cell_bg(c, '2E4057')
    run = c.paragraphs[0].add_run(h)
    run.bold = True; run.font.color.rgb = RGBColor(0xFF,0xFF,0xFF); run.font.size = Pt(9)
    c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp(c.paragraphs[0], 2, 2)

schedules = [
    ('Sprint Risk Review Meeting','Every 2 weeks (end of sprint)','All team members'),
    ('Automated CI/CD Monitor Check','Daily (Docker health / GitHub Actions)','DevOps (automated)'),
    ('Dependency & Security Scan','Weekly (pip-audit / safety)','DevOps, Security Lead'),
    ('ML Model Performance Review','Monthly','ML Engineer, Project Lead'),
    ('Full RMMM Plan Review','Quarterly or after each major release','All team members'),
    ('Post-Incident Review','After any risk materialization event','Risk Manager + affected team'),
]
for review, freq, participants in schedules:
    row = rt4.add_row()
    ctext(row.cells[0], review, size=9, bold=True)
    ctext(row.cells[1], freq, size=9)
    ctext(row.cells[2], participants, size=9)

# ══ 9. GLOSSARY ════════════════════════════════════════════════════════════════
heading(doc, '9. Glossary', 1, sb=8)
glossary = [
    ('RMMM','Risk Mitigation, Monitoring, and Management.'),
    ('RIS','Risk Information Sheet — a detailed profile for a single high-priority risk.'),
    ('SRS','Software Requirements Specification — the formal document defining system requirements.'),
    ('TF-IDF','Term Frequency-Inverse Document Frequency — text similarity algorithm in nlp_engine.py.'),
    ('Cosine Similarity','Measures the angle between two TF-IDF vectors to determine requirement similarity.'),
    ('JWT','JSON Web Token — stateless authentication mechanism used in auth.py.'),
    ('LLM','Large Language Model — Google Gemini 2.5 Flash used for AI insight generation in ai_agent.py.'),
    ('ML Pipeline','scikit-learn ensemble: risk_model, cost_model, delay_model, module_model.'),
    ('NLP Engine','spaCy + TF-IDF component in nlp_engine.py that segments and compares SRS requirements.'),
    ('Volatility','(added+deleted+modified) / total_requirements × 100% — system change intensity metric.'),
    ('Exposure','Risk Priority Index = Probability × Impact (max 100). Risks ≥ 42 are HIGH priority.'),
    ('SQLite WAL','Write-Ahead Logging — SQLite journal mode improving concurrent read/write performance.'),
    ('SPA','Single Page Application — the Vanilla JavaScript frontend of this platform.'),
    ('Multi-tenancy','Architecture binding all AnalysisHistory records to a specific user_id for data isolation.'),
]
for term, defn in glossary:
    p = doc.add_paragraph()
    p.add_run(f'{term}: ').bold = True
    p.runs[0].font.size = Pt(10)
    p.add_run(defn).font.size = Pt(10)
    cp(p, 0, 2)

# ── Save ───────────────────────────────────────────────────────────────────────
import os
out = r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\backend\RMMM_Plan_Final.docx'
doc.save(out)
print(f'SUCCESS: {out}  ({os.path.getsize(out):,} bytes)')
