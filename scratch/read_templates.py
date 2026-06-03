import sys
import docx
from pptx import Presentation

def read_docx(file_path):
    doc = docx.Document(file_path)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text.append(cell.text)
    return '\n'.join(text)

def read_pptx(file_path):
    prs = Presentation(file_path)
    text = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)
    return '\n'.join(text)

print("--- RMMM PLAN TEMPLATE ---")
try:
    print(read_docx(r"backend\Template for RMMM Plan.docx"))
except Exception as e:
    print("Error reading docx:", e)

print("\n\n--- MAINTENANCE PPT TEMPLATE ---")
try:
    print(read_pptx(r"backend\Template for Maintenance Process Model.pptx"))
except Exception as e:
    print("Error reading pptx:", e)
