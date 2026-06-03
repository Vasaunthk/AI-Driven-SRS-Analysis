import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level=1):
    heading = doc.add_heading(text, level=level)
    return heading

def set_cell_bg(cell, fill_color):
    """
    Set background color of a cell using openxml
    """
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), fill_color))
    tcPr.append(shd)

def main():
    doc = docx.Document()
    
    # Title
    title = doc.add_heading('RMMM PLAN', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('Risk Mitigation, Monitoring, and Management Plan', style='Subtitle').alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('Project: AI-driven Software Requirement Specification (SRS) Change Analysis System').alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('Batch -8').alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    # Introduction
    doc.add_heading('Introduction', level=1)
    doc.add_paragraph("This RMMM Plan outlines the identified risks for the AI-driven Software Requirement Specification (SRS) Change Analysis System project, along with strategies for mitigation, monitoring, and management. It follows the standard three-step process: forming a Risk Table, sorting risks by probability, and creating individual Risk Information Sheets (RIS) for each risk.")
    
    # Reference Tables
    doc.add_heading('Reference Tables', level=1)
    doc.add_heading('Risk Category Table', level=2)
    
    categories = [
        ("Product Size", "PS", "Risks related to the overall size, scale, and complexity of the software to be developed"),
        ("Business Impact", "BU", "Risks arising from business constraints such as market conditions, competition, and management decisions"),
        ("Customer Characteristics", "CU", "Risks related to customer behavior, expectations, and the ability to communicate effectively with them"),
        ("Process Definition", "PD", "Risks due to unclear, undefined, or poorly followed software development processes"),
        ("Development Environment", "DE", "Risks associated with the availability, reliability, and quality of development tools and infrastructure"),
        ("Technology to be Built", "TE", "Risks due to the complexity, novelty, or uncertainty of the technology used in the system"),
        ("Staff Size & Experience", "ST", "Risks related to the skills, experience, and availability of the development team")
    ]
    
    table1 = doc.add_table(rows=1, cols=3)
    table1.style = 'Table Grid'
    hdr_cells = table1.rows[0].cells
    hdr_cells[0].text = 'Risk Category'
    hdr_cells[1].text = 'Short Form'
    hdr_cells[2].text = 'Explanation'
    for cell in hdr_cells:
        set_cell_bg(cell, "D9D9D9")
        
    for cat in categories:
        row_cells = table1.add_row().cells
        row_cells[0].text = cat[0]
        row_cells[1].text = cat[1]
        row_cells[2].text = cat[2]
        
    doc.add_paragraph()
    doc.add_heading('Assigning Probability (%) in Risk Analysis', level=2)
    
    table2 = doc.add_table(rows=1, cols=2)
    table2.style = 'Table Grid'
    hdr_cells = table2.rows[0].cells
    hdr_cells[0].text = 'Range'
    hdr_cells[1].text = 'Interpretation'
    for cell in hdr_cells: set_cell_bg(cell, "D9D9D9")
    
    probs = [
        ("80% - 100%", "Very High"),
        ("60% - 79%", "High"),
        ("40% - 59%", "Medium"),
        ("20% - 39%", "Low"),
        ("< 20%", "Very Low")
    ]
    for p in probs:
        row_cells = table2.add_row().cells
        row_cells[0].text = p[0]
        row_cells[1].text = p[1]
        
    doc.add_paragraph()
    doc.add_heading('Step 1: Forming a Risk Table', level=1)
    doc.add_paragraph("A risk table provides a simple technique for risk projection. It consists of six columns: Risk ID, Risk, Risk Category, Probability, Impact, and RMMM (pointer to the mitigation plan).")
    
    risks = [
        (1, "AI Model Overfitting on Synthetic Data", "TE", "70%", "1", "Fine-tune models with real historical data; provide manual override."),
        (2, "NLP Segmentation Failure for Complex Formats", "TE", "60%", "2", "Develop robust pre-processing pipelines; add error handling."),
        (3, "Database Scalability under Heavy Load", "PS", "55%", "2", "Migrate to PostgreSQL for production; use async task processing (Celery)."),
        (4, "Frontend-Backend Integration Issues", "DE", "50%", "2", "Implement polling for long-running NLP tasks instead of blocking HTTP calls."),
        (5, "Scope Creep - Additional Predictive Models", "PS", "45%", "2", "Get strict sign-off on the 4 core models; implement change control."),
        (6, "Inaccurate Stakeholder Expectations", "CU", "40%", "2", "Document TF-IDF and Cosine Similarity metrics clearly; display confidence scores."),
        (7, "Inadequate Team Skills for MLOps", "ST", "35%", "3", "Provide cloud deployment training; use Docker containers."),
        (8, "Third-party Library Deprecation", "TE", "30%", "3", "Pin all dependencies in requirements.txt; use virtual environments.")
    ]
    
    table3 = doc.add_table(rows=1, cols=6)
    table3.style = 'Table Grid'
    hdr_cells = table3.rows[0].cells
    for i, t in enumerate(['RISK ID', 'RISKS', 'CATEGORY', 'PROBABILITY', 'IMPACT', 'RMMM']):
        hdr_cells[i].text = t
        set_cell_bg(hdr_cells[i], "D9D9D9")
        
    for r in risks:
        row_cells = table3.add_row().cells
        for i in range(6):
            row_cells[i].text = str(r[i])
            
    doc.add_paragraph()
    doc.add_heading('Step 2: Risks Sorted in Descending Order of Probability', level=1)
    doc.add_paragraph("The risks are now sorted in descending order based on their probability of occurrence to prioritize the highest-risk items.")
    
    table4 = doc.add_table(rows=1, cols=6)
    table4.style = 'Table Grid'
    hdr_cells = table4.rows[0].cells
    for i, t in enumerate(['RISK ID', 'RISKS', 'CATEGORY', 'PROBABILITY', 'IMPACT', 'RMMM']):
        hdr_cells[i].text = t
        set_cell_bg(hdr_cells[i], "D9D9D9")
        
    for r in risks:
        row_cells = table4.add_row().cells
        for i in range(6):
            row_cells[i].text = str(r[i])
            
    doc.add_page_break()
    doc.add_heading('Step 3: Risk Information Sheets (RIS)', level=1)
    doc.add_paragraph("A detailed Risk Information Sheet (RIS) is prepared for each identified risk.")
    
    ris_details = [
        {
            "id": 1, "prob": "70%", "impact": "1",
            "desc": "AI Model Overfitting on Synthetic Data - The Random Forest models trained on synthetic data may not generalize well to real-world SRS documents, leading to inaccurate risk, cost, and time predictions.",
            "ref": "Sub condition 1: Synthetic data may lack real-world variance. Sub condition 2: Feature extraction might overweigh irrelevant text patterns.",
            "mitigation": "1. Fine-tune models using actual historical JIRA/Confluence datasets. 2. Implement a feedback loop for users to correct ML predictions. 3. Set confidence thresholds for predictions.",
            "contingency": "1. Temporarily disable models showing < 80% accuracy in production. 2. Fall back to manual rule-based heuristics for risk calculation.",
            "trigger": "When model accuracy on real-world test data falls below 80%.",
            "status": "Monitoring (Data collection for fine-tuning initiated)",
            "assigned": "Lead ML Engineer", "originator": "Risk Management Team"
        },
        {
            "id": 2, "prob": "60%", "impact": "2",
            "desc": "NLP Segmentation Failure for Complex Formats - spaCy might fail to properly clean and segment poorly formatted SRS documents (e.g., complex tables, varied bullet lists), causing inaccurate similarities.",
            "ref": "Sub condition 1: Non-standard SRS templates are uploaded. Sub condition 2: PDF to text extraction yields corrupted encoding.",
            "mitigation": "1. Develop rigorous pre-processing and text cleaning pipelines. 2. Use advanced regex and document parsing libraries. 3. Validate text before feeding into the TF-IDF vectorizer.",
            "contingency": "1. Prompt the user to upload the document in a standardized plain text or markdown format. 2. Manually review failed segmentations.",
            "trigger": "When the system reports parsing errors or outputs unreadable segments during analysis.",
            "status": "Monitoring (Pre-processing pipeline under development)",
            "assigned": "NLP Engineer", "originator": "Risk Management Team"
        },
        {
            "id": 3, "prob": "55%", "impact": "2",
            "desc": "Database Scalability under Heavy Load - The SQLite database may lock or bottleneck when multiple users concurrently analyze large SRS documents.",
            "ref": "Sub condition 1: SQLite lacks robust concurrent write capabilities. Sub condition 2: Large document analyses are computationally expensive and take longer.",
            "mitigation": "1. Implement Celery / Redis for asynchronous background processing. 2. Plan migration to PostgreSQL for the production environment.",
            "contingency": "1. Restrict concurrent uploads. 2. Temporarily limit maximum document size to prevent timeouts.",
            "trigger": "When database lock errors occur or average response time exceeds 5 seconds.",
            "status": "Monitoring (Async processing architecture planned)",
            "assigned": "Backend Developer", "originator": "Risk Management Team"
        },
        {
            "id": 4, "prob": "50%", "impact": "2",
            "desc": "Frontend-Backend Integration Issues - Asynchronous API calls from the Vanilla JS frontend may timeout waiting for the FastAPI backend to finish ML processing.",
            "ref": "Sub condition 1: Long-running NLP tasks exceed standard HTTP timeouts. Sub condition 2: Frontend fails to gracefully handle incomplete server responses.",
            "mitigation": "1. Implement status polling endpoints (e.g., /task/{id}/status). 2. Add visual loading indicators on the frontend.",
            "contingency": "1. Increase HTTP timeout limits temporarily. 2. Use WebSockets for real-time task updates if polling fails to scale.",
            "trigger": "When users experience 504 Gateway Timeout errors during document analysis.",
            "status": "Mitigation actions initiated (Polling endpoints implemented)",
            "assigned": "Full Stack Developer", "originator": "Risk Management Team"
        },
        {
            "id": 5, "prob": "45%", "impact": "2",
            "desc": "Scope Creep - Additional Predictive Models - Stakeholders may request new predictive models (e.g., predicting exact developer assignment) mid-development.",
            "ref": "Sub condition 1: Client sees initial ML results and asks for more without adjusting deadlines. Sub condition 2: Unclear boundaries in project deliverables.",
            "mitigation": "1. Finalize and get written sign-off on the 4 core models. 2. Implement strict change control processes.",
            "contingency": "1. Defer new model requests to future sprints. 2. Re-negotiate project timeline if new models are mandatory.",
            "trigger": "When client officially requests features outside the agreed PRD/SRS.",
            "status": "Monitoring (Core models confirmed in PRD)",
            "assigned": "Project Manager", "originator": "Risk Management Team"
        },
        {
            "id": 6, "prob": "40%", "impact": "2",
            "desc": "Inaccurate Stakeholder Expectations - Stakeholders might misinterpret NLP similarity metrics (e.g., expecting 99% similarity to mean perfect semantic parity).",
            "ref": "Sub condition 1: Lack of technical understanding of TF-IDF and Cosine Similarity limitations.",
            "mitigation": "1. Document algorithms clearly in non-technical terms. 2. Display informative tooltips explaining the confidence metrics in the UI.",
            "contingency": "1. Conduct demonstration meetings to clarify system capabilities. 2. Adjust threshold values based on stakeholder feedback.",
            "trigger": "When stakeholders report 'bugs' that are actually mathematical realities of the chosen NLP approach.",
            "status": "Monitoring (Documentation and tooltips added)",
            "assigned": "Project Manager", "originator": "Risk Management Team"
        },
        {
            "id": 7, "prob": "35%", "impact": "3",
            "desc": "Inadequate Team Skills for MLOps - The team may struggle with deploying Scikit-Learn models and FastAPI to a scalable cloud production environment.",
            "ref": "Sub condition 1: Team has local dev experience but limited cloud deployment expertise. Sub condition 2: Dockerization of ML dependencies proves complex.",
            "mitigation": "1. Provide training on Docker and cloud platforms (AWS/GCP/Render). 2. Simplify the stack before initial deployment.",
            "contingency": "1. Deploy on a simple PaaS (like Render or Heroku) initially. 2. Bring in an external MLOps consultant or mentor.",
            "trigger": "When deployment sprint falls behind schedule due to infrastructure issues.",
            "status": "Monitoring (Docker research in progress)",
            "assigned": "DevOps Lead", "originator": "Risk Management Team"
        },
        {
            "id": 8, "prob": "30%", "impact": "3",
            "desc": "Third-party Library Deprecation - Dependencies like spaCy or Scikit-Learn may update and break existing code.",
            "ref": "Sub condition 1: Automatic package updates break compatibility with existing pickled models.",
            "mitigation": "1. Pin exact dependency versions in requirements.txt. 2. Use isolated virtual environments.",
            "contingency": "1. Revert to previous stable versions immediately if a break occurs. 2. Allocate time for upgrading code to new library API.",
            "trigger": "When unit tests or application start fails due to package version errors.",
            "status": "Monitoring (requirements.txt frozen)",
            "assigned": "Backend Developer", "originator": "Risk Management Team"
        }
    ]
    
    for r in ris_details:
        doc.add_heading(f"RIS for Risk {r['id']} - {r['prob']} Probability", level=2)
        doc.add_paragraph()
        
        table = doc.add_table(rows=8, cols=2)
        table.style = 'Table Grid'
        
        # Row 0: Header info
        table.cell(0,0).text = f"Risk ID: {r['id']}   Date: 14/04/2026"
        table.cell(0,1).text = f"Probability: {r['prob']}   Impact: {r['impact']}"
        set_cell_bg(table.cell(0,0), "D9D9D9")
        set_cell_bg(table.cell(0,1), "D9D9D9")
        
        # Row 1: Description
        table.cell(1,0).text = "Description"
        table.cell(1,1).text = r['desc']
        
        # Row 2: Refinement & Context
        table.cell(2,0).text = "Refinement & Context"
        table.cell(2,1).text = r['ref']
        
        # Row 3: Mitigation
        table.cell(3,0).text = "Mitigation & Monitoring Strategies"
        table.cell(3,1).text = r['mitigation']
        
        # Row 4: Contingency
        table.cell(4,0).text = "Contingency Plan and Management"
        table.cell(4,1).text = r['contingency']
        
        # Row 5: Trigger
        table.cell(5,0).text = "Trigger"
        table.cell(5,1).text = r['trigger']
        
        # Row 6: Status
        table.cell(6,0).text = "Status"
        table.cell(6,1).text = r['status']
        
        # Row 7: Assigned To / Originator
        table.cell(7,0).text = f"Assigned To: {r['assigned']}"
        table.cell(7,1).text = f"Originator: {r['originator']}"
        
        # Fix column widths (approximate)
        for row in table.rows:
            row.cells[0].width = Inches(2.0)
            row.cells[1].width = Inches(4.5)
            
        doc.add_paragraph()

    doc.save(r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\SRS_Change_Analysis_RMMM_Plan.docx')
    print("RMMM Plan generated successfully.")

if __name__ == '__main__':
    main()
