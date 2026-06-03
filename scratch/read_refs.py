import docx
import PyPDF2
import os

print("--- Sprint 2 Functional Document ---")
doc = docx.Document("Sprint2_FunctionalDocument_Corrected (1).docx")
for para in doc.paragraphs:
    if para.text.strip():
        print(para.text)

print("\n--- SPR (2).pdf ---")
with open("SPR (2).pdf", "rb") as f:
    reader = PyPDF2.PdfReader(f)
    for page in reader.pages:
        print(page.extract_text())

print("\n--- FTC (1).pdf ---")
with open("FTC (1).pdf", "rb") as f:
    reader = PyPDF2.PdfReader(f)
    for page in reader.pages:
        print(page.extract_text())
