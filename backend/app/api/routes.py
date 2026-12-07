from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.models.schemas import TenderAnalysisResponse, CompanyProfile, MatchResult
from app.services.pdf_parser import parse_pdf
from app.services.llm_service import analyze_tender
from app.services.company_profile import get_company_profile
from app.services.matching_service import match_company_to_tender

router = APIRouter()

@router.get("/company/{inn}", response_model=CompanyProfile)
async def get_company(inn: str):
    if len(inn) not in (10, 12):
        raise HTTPException(status_code=400, detail="ИНН должен содержать 10 или 12 цифр")
    return await get_company_profile(inn)

@router.post("/analyze", response_model=TenderAnalysisResponse)
async def analyze_tender_document(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Файл должен быть PDF")
    try:
        text = await parse_pdf(file)
        if not text.strip():
            raise HTTPException(status_code=400, detail="Не удалось извлечь текст из PDF")
        return await analyze_tender(text)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка: {str(e)}")

@router.post("/match", response_model=MatchResult)
async def match_tender_with_company(
    file: UploadFile = File(...),
    inn: str = Form(...),
    has_fstec_license: bool = Form(False),
    has_fsb_license: bool = Form(False),
    has_mintsifry_registry: bool = Form(False),
    software_in_registry: bool = Form(False),
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Файл должен быть PDF")
    try:
        company = await get_company_profile(inn)
        company.has_fstec_license = has_fstec_license
        company.has_fsb_license = has_fsb_license
        company.has_mintsifry_registry = has_mintsifry_registry
        company.software_in_registry = software_in_registry
        text = await parse_pdf(file)
        if not text.strip():
            raise HTTPException(status_code=400, detail="Не удалось извлечь текст")
        tender = await analyze_tender(text)
        return match_company_to_tender(company, tender)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка: {str(e)}")