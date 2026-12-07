from fastapi import UploadFile
from pypdf import PdfReader
import io

async def parse_pdf(file: UploadFile) -> str:
    contents = await file.read()
    pdf_file = io.BytesIO(contents)
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text