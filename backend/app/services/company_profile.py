from app.models.schemas import CompanyProfile

async def get_company_profile(inn: str) -> CompanyProfile:
    return CompanyProfile(
        inn=inn,
        name=f"ООО «Компания» (ИНН {inn})",
        status="Действующая",
        okveds=["62.01 Разработка ПО"],
        is_in_rnp=False,
    )