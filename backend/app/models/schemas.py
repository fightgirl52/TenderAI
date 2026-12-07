from pydantic import BaseModel, Field
from typing import List, Optional

class CompanyProfile(BaseModel):
    inn: str
    name: str
    status: str
    okveds: List[str] = Field(default_factory=list)
    is_in_rnp: bool = False
    has_fstec_license: bool = False
    has_fsb_license: bool = False
    has_mintsifry_registry: bool = False
    software_in_registry: bool = False

class TenderAnalysisResponse(BaseModel):
    tender_name: str
    law_type: str
    procurement_method: str
    okpd2_codes: List[str] = Field(default_factory=list)
    is_it_procurement: bool = False
    initial_price: str = "Не указано"
    bid_security: str = "Не указано"
    contract_security: str = "Не указано"
    requires_russian_software_registry: bool = False
    requires_fstec_license: bool = False
    requires_fsb_license: bool = False
    technical_requirements: List[str] = Field(default_factory=list)
    required_experience: Optional[str] = None
    red_flags: List[str] = Field(default_factory=list)
    summary: str = ""
    raw_text_length: int = 0

class MatchResult(BaseModel):
    readiness_score: int = 0
    has_blockers: bool = False
    ready_items: List[str] = Field(default_factory=list)
    to_prepare_items: List[str] = Field(default_factory=list)
    blockers: List[str] = Field(default_factory=list)
    recommendation: str = ""