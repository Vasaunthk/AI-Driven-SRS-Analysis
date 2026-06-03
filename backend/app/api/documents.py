from fastapi import APIRouter, File, UploadFile, HTTPException, Form
import docx
import PyPDF2
from io import BytesIO

router = APIRouter()

def extract_text_from_file(file_content: bytes, filename: str) -> str:
    text = ""
    try:
        if filename.endswith(".txt"):
            text = file_content.decode("utf-8")
        elif filename.endswith(".docx"):
            doc = docx.Document(BytesIO(file_content))
            text = "\n".join([p.text for p in doc.paragraphs])
        elif filename.endswith(".pdf"):
            reader = PyPDF2.PdfReader(BytesIO(file_content))
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
        else:
            raise ValueError("Unsupported file format.")
    except Exception as e:
        raise ValueError(f"Failed to parse document: {str(e)}")
    return text

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Accepts a .txt, .docx, or .pdf file and extracts its text.
    In a full production scenario, we'd save the file or text to a database.
    """
    if not file.filename.endswith(('.txt', '.docx', '.pdf')):
        raise HTTPException(status_code=400, detail="Only .txt, .docx, and .pdf files are supported.")
    
    content = await file.read()
    
    try:
        extracted_text = extract_text_from_file(content, file.filename)
        return {
            "filename": file.filename,
            "text": extracted_text,
            "message": "File processed successfully"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/compare")
async def compare_documents(
    old_file: UploadFile = File(...), 
    new_file: UploadFile = File(...)
):
    """
    Directly accepts two files (Old Version and New Version) and returns text extraction.
    This can be sent to the /api/analysis model or parsed here.
    """
    if not old_file.filename.endswith(('.txt', '.docx', '.pdf')) or not new_file.filename.endswith(('.txt', '.docx', '.pdf')):
        raise HTTPException(status_code=400, detail="Only .txt, .docx, and .pdf files are supported.")
    
    try:
        old_content = await old_file.read()
        new_content = await new_file.read()
        
        old_text = extract_text_from_file(old_content, old_file.filename)
        new_text = extract_text_from_file(new_content, new_file.filename)
        
        return {
            "old_filename": old_file.filename,
            "new_filename": new_file.filename,
            "old_extracted_text": old_text,
            "new_extracted_text": new_text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison extraction failed: {str(e)}")

