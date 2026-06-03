from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

OUT = r"c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\SRS_RMMM_Plan.docx"

def shd(cell, hex_col="BDD7EE"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_col}" w:val="clear"/>'))

def hdr(table, cols, color="BDD7EE"):
    cells = table.rows[0].cells
    for i, c in enumerate(cols):
        cells[i].text = ""
        r = cells[i].paragraphs[0].add_run(c)
        r.bold = True
        shd(cells[i], color)

def risk_table(doc, rows):
    t = doc.add_table(rows=1, cols=6)
    t.style = "Table Grid"
    hdr(t, ["RISK ID","RISKS","CATEGORY","PROBABILITY","IMPACT","RMMM"])
    widths = [0.55, 2.1, 0.85, 0.9, 0.7, 2.4]
    for rv in rows:
        rc = t.add_row().cells
        for i, v in enumerate(rv):
            rc[i].text = str(v)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)

def ris_sheet(doc, d):
    doc.add_heading(f"RIS for Risk {d['id']} \u2013 {d['prob']} Probability", level=2)
    t = doc.add_table(rows=8, cols=2)
    t.style = "Table Grid"
    pairs = [
        (f"Risk ID: {d['id']}     Date: 30/04/2026", f"Probability: {d['prob']}     Impact: {d['impact']}"),
        ("Description", d["desc"]),
        ("Refinement & Context", d["ref"]),
        ("Mitigation & Monitoring Strategies", d["mit"]),
        ("Contingency Plan and Management", d["con"]),
        ("Trigger", d["trigger"]),
        ("Status", d["status"]),
        (f"Assigned To: {d['assigned']}", "Originator: Risk Management Team"),
    ]
    for i, (a, b) in enumerate(pairs):
        t.cell(i,0).text = a
        t.cell(i,1).text = b
        if i == 0:
            shd(t.cell(i,0)); shd(t.cell(i,1))
    for row in t.rows:
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.5)
    doc.add_paragraph()

# ─────────────────────────────────────────────────────────────────────────────
doc = Document()

p = doc.add_heading("RMMM PLAN", 0); p.alignment = WD_ALIGN_PARAGRAPH.CENTER

for txt, bold in [
    ("Risk Mitigation, Monitoring, and Management Plan", True),
    ("Project: AI-Driven SRS Change Analysis System", True),
    ("Batch \u2013 8", False),
]:
    pp = doc.add_paragraph(txt)
    pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if bold: pp.runs[0].bold = True

doc.add_paragraph()

# INTRODUCTION
doc.add_heading("Introduction", level=1)
doc.add_paragraph(
    "This RMMM Plan outlines the identified risks for the AI-Driven Software Requirement "
    "Specification (SRS) Change Analysis System project, along with strategies for mitigation, "
    "monitoring, and management. The system uses NLP (spaCy + TF-IDF / Cosine Similarity) to "
    "detect changes between SRS documents and uses Scikit-Learn Random Forest models to predict "
    "Risk Level, Cost Impact, Time Delay, and Affected Module. "
    "It follows the standard three-step process: forming a Risk Table, sorting risks by "
    "probability, and creating individual Risk Information Sheets (RIS) for each risk."
)

# REFERENCE TABLES
doc.add_heading("Reference Tables", level=1)
doc.add_heading("Risk Category Table", level=2)

cats = [
    ("Product Size","PS","Risks related to overall size, scale, and complexity of the software to be developed."),
    ("Business Impact","BU","Risks from business constraints such as competition and management decisions."),
    ("Customer Characteristics","CU","Risks related to customer behavior, expectations, and communication."),
    ("Process Definition","PD","Risks from unclear or poorly followed software development processes."),
    ("Development Environment","DE","Risks about availability and quality of development tools and infrastructure."),
    ("Technology to be Built","TE","Risks from complexity or novelty of the technology used in the system."),
    ("Staff Size & Experience","ST","Risks related to skills, experience, and availability of the development team."),
]
t1 = doc.add_table(rows=1, cols=3); t1.style = "Table Grid"
hdr(t1, ["Risk Category","Short Form","Explanation"])
for c in cats:
    r = t1.add_row().cells; r[0].text=c[0]; r[1].text=c[1]; r[2].text=c[2]

doc.add_paragraph()
doc.add_heading("Assigning Probability (%) in Risk Analysis", level=2)
t2 = doc.add_table(rows=1, cols=2); t2.style = "Table Grid"
hdr(t2, ["Range","Interpretation"])
for rng, i in [("80%\u2013100%","Very High"),("60%\u201379%","High"),("40%\u201359%","Medium"),("20%\u201339%","Low"),("< 20%","Very Low")]:
    r = t2.add_row().cells; r[0].text=rng; r[1].text=i

doc.add_paragraph()
doc.add_heading("Risk Severity Category Table \u2013 Gives the value for Impact", level=2)
t3 = doc.add_table(rows=1, cols=5); t3.style = "Table Grid"
hdr(t3, ["Category","Level","Performance","Cost","Impact"])
sevs = [
    ("Catastrophic","1","Mission failure due to unmet requirement","Costs >$500K and major schedule delays","1"),
    ("Catastrophic","2","Significant degradation of technical performance","Significant budget overrun likely","1"),
    ("Critical","1","System performance degrades; mission success questionable","Operational delays; costs $100K\u2013$500K","2"),
    ("Critical","2","Some reduction in technical performance","Possible financial overruns","2"),
    ("Marginal","1","Degradation of secondary mission","Recoverable slips; costs $1K\u2013$100K","3"),
    ("Marginal","2","Minimal reduction in performance","Sufficient financial resources","3"),
    ("Negligible","1","Inconvenience or non-operational impact","Minor cost/schedule impact < $1K","4"),
    ("Negligible","2","No reduction in performance","Possible budget underrun","4"),
]
for s in sevs:
    r = t3.add_row().cells
    for i, v in enumerate(s): r[i].text = v

# STEP 1
doc.add_paragraph()
doc.add_heading("Step 1: Forming a Risk Table", level=1)
doc.add_paragraph(
    "A risk table provides a simple technique for risk projection. It consists of six columns: "
    "Risk ID, Risk, Risk Category, Probability, Impact, and RMMM (pointer to the mitigation plan). "
    "The table below lists all identified risks for the AI-Driven SRS Change Analysis System project."
)

RISKS = [
    (1,"AI/ML Model Overfitting on Synthetic Training Data","TE","70%",1,
     "Validate with real JIRA data; set confidence thresholds; provide manual override."),
    (2,"NLP Segmentation Failure on Poorly Formatted SRS Documents","TE","65%",2,
     "Build robust pre-processing pipelines; validate text before TF-IDF vectorization."),
    (3,"Scope Creep \u2013 Requests for Additional Predictive Models","PS","55%",2,
     "Get sign-off on 4 core models; implement formal change-control process."),
    (4,"Database Scalability Issues Under Concurrent Load","PS","50%",2,
     "Use async task queue (Celery/Redis); plan PostgreSQL migration for production."),
    (5,"Sprint Deadline Overrun","PD","45%",2,
     "Add 10\u201315% buffer; break tasks into smaller units; track via MS Planner."),
    (6,"Frontend\u2013Backend Integration Timeouts","DE","40%",2,
     "Implement polling endpoints (/task/{id}/status); add animated loading indicators."),
    (7,"Inadequate Team Skills for MLOps / Cloud Deployment","ST","35%",3,
     "Provide Docker/cloud training; deploy on Render first; engage faculty mentor."),
    (8,"Third-party Library Deprecation Breaking Pickled Models","TE","30%",3,
     "Pin all deps in requirements.txt; use isolated virtual environments."),
]

risk_table(doc, RISKS)

# STEP 2
doc.add_paragraph()
doc.add_heading("Step 2: Risks Sorted in Descending Order of Probability", level=1)
doc.add_paragraph(
    "The risks are now sorted in descending order based on their probability of occurrence "
    "to prioritize the highest-risk items for immediate attention."
)
risk_table(doc, RISKS)

# STEP 3
doc.add_page_break()
doc.add_heading("Step 3: Risk Information Sheets (RIS)", level=1)
doc.add_paragraph(
    "A detailed Risk Information Sheet (RIS) is prepared for each identified risk, providing "
    "complete information on description, refinement, mitigation strategies, contingency plans, "
    "triggers, and current status."
)

RIS = [
  dict(id=1,prob="70%",impact="1",
    desc="AI/ML Model Overfitting on Synthetic Training Data \u2013 The four Random Forest models (Risk Level, Cost Impact, Time Delay, Affected Module) are trained on a 5,000-sample synthetic dataset. These models may not generalize to real-world SRS documents, producing inaccurate predictions in production.",
    ref="Sub condition 1: Synthetic data follows strict mathematical rules with Gaussian noise that may not reflect true variance in real project histories. Sub condition 2: TF-IDF feature vectors may over-weight irrelevant text patterns. Sub condition 3: Model achieves >95% on synthetic test split but may fail on real JIRA/Confluence exports.",
    mit="1. Collect and incorporate real historical JIRA/Confluence sprint data to fine-tune models. 2. Implement a user-feedback loop to flag incorrect predictions. 3. Set prediction confidence thresholds; display low-confidence warnings in the UI. 4. Monitor model drift post-deployment with periodic retraining.",
    con="1. Fall back to rule-based heuristics (e.g., risk = High if >30% of requirements changed) if model accuracy drops below 80%. 2. Temporarily disable ML predictions and display manual estimation guidelines. 3. Communicate limitations clearly to stakeholders via UI disclaimers.",
    trigger="When prediction accuracy on real-world inputs falls below 80% on cross-validation.",
    status="Monitoring (Real-data collection planned for Sprint 3)",
    assigned="Lead ML Engineer"),

  dict(id=2,prob="65%",impact="2",
    desc="NLP Segmentation Failure on Poorly Formatted SRS Documents \u2013 The spaCy (en_core_web_sm) pipeline may fail to correctly clean and sentence-segment SRS documents containing complex tables, non-standard bullet lists, or corrupted PDF-to-text output, leading to inaccurate Cosine Similarity scores.",
    ref="Sub condition 1: Non-standard SRS templates (heavily table-based documents) may produce garbled text after extraction. Sub condition 2: PDF-to-text extraction may yield broken encoding or merged sentences. Sub condition 3: Special characters and section numbering may confuse the spaCy tokenizer.",
    mit="1. Build a rigorous pre-processing pipeline: strip headers/footers, normalize Unicode, remove non-alphabetic noise before passing to spaCy. 2. Validate segment count before proceeding with similarity scoring. 3. Add unit tests for known edge-case SRS templates. 4. Allow users to upload plain-text (.txt) as an alternative to PDF/DOCX.",
    con="1. If segmentation produces fewer than 5 valid sentences, reject the document and prompt the user to upload a cleaner format. 2. Log failed segmentations for manual review. 3. Provide a raw-text preview so users can verify extraction quality before analysis.",
    trigger="When the system outputs fewer than 5 valid requirement segments or encounters a parsing exception.",
    status="Monitoring (Pre-processing pipeline under active development in nlp_engine.py)",
    assigned="NLP Engineer"),

  dict(id=3,prob="55%",impact="2",
    desc="Scope Creep \u2013 Requests for Additional Predictive Models \u2013 Stakeholders may request new ML models (e.g., predicting developer assignment or regulatory compliance risk) beyond the four agreed models mid-development.",
    ref="Sub condition 1: Initial ML results may excite stakeholders into requesting more granular predictions without adjusting timelines. Sub condition 2: Boundaries between the four agreed models and extras are not contractually frozen. Sub condition 3: Faculty/advisor feedback may introduce new analytical requirements.",
    mit="1. Obtain formal written sign-off on the four core models as the complete deliverable scope. 2. Maintain a formal Change Control Log; any new model request must be reviewed before sprint work begins. 3. Conduct weekly stakeholder demos to manage expectations proactively.",
    con="1. Defer any out-of-scope model request to a future sprint. 2. Re-negotiate project timeline if a new model is deemed mandatory by the advisor. 3. Document deferred features in the product backlog.",
    trigger="When a stakeholder formally requests features outside the agreed PRD/SRS scope.",
    status="Monitoring (Four core models confirmed and signed off in PRD)",
    assigned="Project Manager"),

  dict(id=4,prob="50%",impact="2",
    desc="Database Scalability Issues Under Concurrent Load \u2013 The SQLite file-based database may produce table-lock errors or slow response times when multiple users concurrently submit large SRS documents for analysis.",
    ref="Sub condition 1: SQLite has limited concurrent write support; simultaneous analysis requests may cause database lock contention. Sub condition 2: Large SRS documents require expensive NLP processing, increasing transaction hold times. Sub condition 3: No caching layer exists, causing repeated expensive DB reads for the history dashboard.",
    mit="1. Implement Celery + Redis as an async task queue to decouple document analysis from the HTTP request lifecycle. 2. Plan and execute migration from SQLite to PostgreSQL for production. 3. Add database indexing on user_id, created_at, and project_name columns. 4. Implement in-memory caching for the history dashboard endpoint.",
    con="1. Temporarily restrict maximum concurrent analysis sessions per user if lock errors occur. 2. Limit maximum document size to 500 KB until async processing is deployed. 3. Notify users of scheduled maintenance windows during database migration.",
    trigger="When database lock errors occur or analysis API response time exceeds 5 seconds under load.",
    status="Monitoring (Async processing architecture planned for Sprint 3; PostgreSQL migration pending)",
    assigned="Backend Developer"),

  dict(id=5,prob="45%",impact="2",
    desc="Sprint Deadline Overrun \u2013 Sprints may overrun their planned deadlines due to underestimated task complexity in ML pipeline integration, unclear sub-task dependencies, or reduced team availability during academic examination periods.",
    ref="Sub condition 1: Initial task estimates for NLP pipeline integration were overly optimistic without accounting for data-cleaning complexity. Sub condition 2: Dependencies between backend ML endpoints and frontend result rendering create sequential blockers. Sub condition 3: Team availability may be reduced during end-semester examinations.",
    mit="1. Add 10\u201315% buffer time to each sprint plan. 2. Break all tasks into independently deliverable units of \u22644 hours effort. 3. Track daily progress in MS Planner with clear completion criteria. 4. Identify and document all task dependencies during sprint planning to prevent blockers.",
    con="1. Revise sprint scope mid-sprint if progress is below 50% at the midpoint. 2. Reallocate tasks from blocked team members to available ones. 3. Communicate revised timelines to faculty/advisor proactively. 4. Defer non-critical UI enhancements and protect core ML deliverables.",
    trigger="When sprint progress is below 50% at the midpoint of the sprint timeline.",
    status="Monitoring (Sprint 1 completed on schedule; Sprint 2 in progress)",
    assigned="Scrum Master / Project Lead"),

  dict(id=6,prob="40%",impact="2",
    desc="Frontend\u2013Backend Integration Timeouts \u2013 The Vanilla JS SPA makes synchronous HTTP calls to FastAPI endpoints. Long-running NLP + ML analysis tasks may exceed HTTP timeout thresholds, causing 504 Gateway Timeout errors and a broken user experience.",
    ref="Sub condition 1: TF-IDF vectorization and Random Forest inference on large documents may take 10\u201330 seconds, exceeding default HTTP timeouts. Sub condition 2: The frontend has no intermediate progress feedback, making the UI appear frozen. Sub condition 3: No retry or resumption logic exists if a connection drops mid-analysis.",
    mit="1. Implement async task submission: POST /analyze returns a task_id immediately; frontend polls GET /task/{task_id}/status. 2. Add animated loading indicators and progress bars during analysis. 3. Increase uvicorn/gunicorn worker timeout settings as a short-term fix. 4. Consider WebSocket updates for real-time progress streaming.",
    con="1. If polling fails, display a user-friendly error with a Retry button. 2. Store partial analysis state in the DB so users can resume without re-uploading. 3. Implement client-side timeout detection with a clear error message and support contact.",
    trigger="When users experience 504 Gateway Timeout errors or the UI freezes for >15 seconds.",
    status="Mitigation actions initiated (Polling endpoints designed; implementation in Sprint 2)",
    assigned="Full Stack Developer"),

  dict(id=7,prob="35%",impact="3",
    desc="Inadequate Team Skills for MLOps / Cloud Deployment \u2013 The team has strong local development experience but may lack expertise to Dockerize the FastAPI + Scikit-Learn application and deploy it to a scalable cloud environment with SSL, reverse proxying, and persistent volume management.",
    ref="Sub condition 1: Dockerizing Python ML applications with large binary dependencies (spaCy models, pickled Random Forest files) is non-trivial. Sub condition 2: Configuring Nginx as a reverse proxy with SSL certificates requires DevOps knowledge the team may not possess. Sub condition 3: Cloud cost management and environment variable security in production are unfamiliar.",
    mit="1. Provide targeted training on Docker, Docker Compose, and Render/Heroku PaaS deployment. 2. Use a pre-built FastAPI Docker template to simplify initial container setup. 3. Engage the faculty advisor or an external MLOps mentor for the deployment sprint. 4. Document all deployment steps in a runbook for reproducibility.",
    con="1. Deploy on a managed PaaS (Render or Railway) as a fallback if full Docker deployment is not achievable within the sprint. 2. Extend the deployment sprint timeline and communicate the delay to stakeholders. 3. Submit a containerized local demo as the interim deliverable.",
    trigger="When the deployment sprint falls more than 3 days behind schedule due to infrastructure issues.",
    status="Monitoring (Docker research initiated; Render deployment targeted for Sprint 3)",
    assigned="DevOps Lead"),

  dict(id=8,prob="30%",impact="3",
    desc="Third-party Library Deprecation Breaking Pickled Models \u2013 Key dependencies (spaCy, Scikit-Learn, sentence-transformers) may release breaking API updates, rendering existing serialized (.pkl) Random Forest model files incompatible and causing the analysis backend to crash.",
    ref="Sub condition 1: Scikit-Learn\u2019s joblib pickle format is version-sensitive; models pickled on one version may fail to load on a newer version. Sub condition 2: spaCy\u2019s en_core_web_sm pipeline may change between versions. Sub condition 3: pip install --upgrade commands or CI/CD auto-updates could silently break the environment.",
    mit="1. Pin all dependency versions explicitly in requirements.txt (e.g., scikit-learn==1.4.2). 2. Use isolated virtual environments (venv) for development and production. 3. Add automated unit tests that load and run each pickled model as part of the CI pipeline. 4. Document the exact Python and library versions used to generate each model file.",
    con="1. Revert immediately to the pinned stable version if a breaking change is detected. 2. Retrain and re-pickle all affected models under the new library version. 3. Allocate a dedicated 1-day dependency-upgrade task in the maintenance backlog for each major library release.",
    trigger="When unit tests or application startup fails due to pickle load errors or API import errors.",
    status="Monitoring (requirements.txt pinned; virtual environment documented in README)",
    assigned="Backend Developer"),
]

for d in RIS:
    ris_sheet(doc, d)

doc.save(OUT)
print("Done -> " + OUT)
