import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pptx import Presentation
from pptx.util import Inches, Pt as PptPt
import os

def generate_rmmm_docx(output_path):
    doc = docx.Document()
    
    # Title
    title = doc.add_heading('Risk Management, Mitigation, and Monitoring (RMMM) Plan', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('Project: Requirement Change Analysis Platform (V6)')
    doc.add_paragraph('Date: April 14, 2026')
    doc.add_paragraph('Prepared By: Vasau (Project Lead)')
    
    doc.add_heading('1. Risk Table', level=1)
    
    table = doc.add_table(rows=1, cols=6)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'ID'
    hdr_cells[1].text = 'Risks'
    hdr_cells[2].text = 'Category'
    hdr_cells[3].text = 'Probability'
    hdr_cells[4].text = 'Impact'
    hdr_cells[5].text = 'RMMM Strategy'
    
    risks = [
        ['1', 'AI Inaccuracy in Requirement Extraction', 'TE', '30%', '2', 'Use high-precision NLP models; manual review flag'],
        ['2', 'External LLM API Latency/Downtime', 'DE', '25%', '1', 'Implement local fallback algorithms; caching results'],
        ['3', 'Scalability on Large SRS Documents', 'PS', '40%', '2', 'Asynchronous processing; horizontal scaling'],
        ['4', 'Data Privacy & Tenant Isolation Leak', 'BU', '15%', '1', 'Strict JWT validation; row-level DB security'],
        ['5', 'Complexity of Semantic Similarity Mapping', 'TE', '35%', '2', 'Iterative fine-tuning of embedding thresholds'],
        ['6', 'Inaccurate Budget/Timeline Estimation', 'CU', '30%', '3', 'Regular sprint monitoring; buffer time allocation']
    ]
    
    for r in risks:
        row_cells = table.add_row().cells
        for i in range(len(r)):
            row_cells[i].text = r[i]

    doc.add_heading('2. Risk Information Sheet (RIS) - Risk ID 1', level=1)
    
    ris_table = doc.add_table(rows=5, cols=2)
    ris_table.style = 'Table Grid'
    
    ris_data = [
        ['Risk ID', '1'],
        ['Probability', '30%'],
        ['Impact', '2 (Critical)'],
        ['Description', 'The AI engine (Gemini/ML) fails to correctly identify a requirement as "Modified", leading to missed impact analysis.'],
        ['Refinement', 'Sub-condition 1: Ambiguous wording in SRS.\nSub-condition 2: Overlapping requirement IDs.']
    ]
    
    for i, data in enumerate(ris_data):
        ris_table.rows[i].cells[0].text = data[0]
        ris_table.rows[i].cells[1].text = data[1]
        
    doc.add_heading('Mitigation & Monitoring', level=2)
    doc.add_paragraph('- Use Sentence Transformers for semantic matching instead of simple keyword search.\n- Implement a "Similarity Score" threshold (currently 0.75) that flags low-confidence matches for human review.')
    
    doc.add_heading('Contingency Plan', level=2)
    doc.add_paragraph('In case of high error rates, revert to the "Old vs New" direct text diff algorithm and alert the developer team for model recalibration.')

    # Category Definitions
    doc.add_heading('3. Risk Category Definitions', level=1)
    defs = [
        ('TE', 'Technology to be Built: Complexity and novelty of AI integration.'),
        ('DE', 'Development Environment: Risks associated with external APIs and tools.'),
        ('PS', 'Product Size: Challenges related to large document processing.'),
        ('BU', 'Business Impact: Security, multi-tenancy, and compliance.'),
        ('CU', 'Customer Characteristics: User expectations and project management.')
    ]
    for cat, desc in defs:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f'{cat}: ').bold = True
        p.add_run(desc)

    doc.save(output_path)
    print(f"Generated DOCX at {output_path}")

def generate_maintenance_pptx(output_path):
    prs = Presentation()
    
    # Slide 1: Title
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Requirement Change Analysis Platform"
    subtitle.text = "Maintenance Process Model\nTeam: Vasau & Project Team"
    
    # Slide 2: Selection
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Suitable Maintenance Process Model"
    content = slide.placeholders[1]
    content.text = "Model Selected: Iterative Enhancement Model"
    
    # Slide 3: Justification
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Justification for Iterative Enhancement"
    content = slide.placeholders[1]
    content.text = (
        "1. Modular AI Architecture: Allows independent updates to the NLP engine without affecting the FastAPI core.\n"
        "2. Evolutionary Requirements: The dashboard and report features follow a roadmap of continuous refinement.\n"
        "3. User Feedback Loops: The system is designed to learn from analysis history and user corrections.\n"
        "4. Low Risk Deployment: Enhancements can be tested and pushed to specific tenants incrementally."
    )
    
    prs.save(output_path)
    print(f"Generated PPTX at {output_path}")

if __name__ == "__main__":
    base_dir = r'c:\Users\vasau\OneDrive\Desktop\REQUIREMENT_CHANGE_PRD\backend'
    generate_rmmm_docx(os.path.join(base_dir, 'RMMM_Plan_Final.docx'))
    generate_maintenance_pptx(os.path.join(base_dir, 'Maintenance_Process_Model_Final.pptx'))
