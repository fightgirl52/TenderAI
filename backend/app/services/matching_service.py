from app.models.schemas import CompanyProfile, TenderAnalysisResponse, MatchResult

def match_company_to_tender(company: CompanyProfile, tender: TenderAnalysisResponse) -> MatchResult:
    ready, to_prepare, blockers = [], [], []
    
    if company.status == "Действующая":
        ready.append("✅ Компания действующая")
    else:
        blockers.append(f"🚫 Статус: {company.status}")
    
    if not company.is_in_rnp:
        ready.append("✅ Нет в РНП")
    
    if tender.is_it_procurement:
        ready.append("✅ IT-закупка")
    
    if tender.requires_russian_software_registry:
        if company.software_in_registry:
            ready.append("✅ ПО в Реестре Минцифры")
        else:
            blockers.append("🚫 Нужно ПО из Реестра Минцифры")
    
    if tender.requires_fstec_license:
        if company.has_fstec_license:
            ready.append("✅ Лицензия ФСТЭК")
        else:
            blockers.append("🚫 Нужна лицензия ФСТЭК")
    
    if tender.requires_fsb_license:
        if company.has_fsb_license:
            ready.append("✅ Лицензия ФСБ")
        else:
            blockers.append("🚫 Нужна лицензия ФСБ")
    
    if tender.required_experience:
        to_prepare.append(f"📋 Опыт: {tender.required_experience}")
    if tender.technical_requirements:
        to_prepare.append(f"📋 {len(tender.technical_requirements)} тех. требований")
    
    total = len(ready) + len(to_prepare) + len(blockers)
    score = int((len(ready) / total) * 100) if total > 0 else 50
    
    if blockers:
        rec = "❌ НЕ УЧАСТВОВАТЬ"
    elif score >= 70:
        rec = "✅ УЧАСТВОВАТЬ"
    elif score >= 40:
        rec = "⚠️ УТОЧНИТЬ"
    else:
        rec = "⚠️ РИСКОВАННО"
    
    return MatchResult(readiness_score=score, has_blockers=len(blockers)>0,
                       ready_items=ready, to_prepare_items=to_prepare,
                       blockers=blockers, recommendation=rec)