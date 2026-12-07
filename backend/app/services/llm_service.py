from langchain_core.output_parsers import JsonOutputParser
from app.models.schemas import TenderAnalysisResponse
from dotenv import load_dotenv
import os
import json

load_dotenv()

GIGA_PASSWORD = os.getenv("GIGA_PASSWORD", "")
GIGA_SCOPE = "GIGACHAT_API_PERS"

def call_gigachat(system_prompt, user_prompt, temperature=0.1):
    from gigachat import GigaChat
    from gigachat.models import Chat, Messages, MessagesRole

    with GigaChat(
        credentials=GIGA_PASSWORD,
        verify_ssl_certs=False,
        scope=GIGA_SCOPE,
        model="GigaChat-2"
    ) as giga:
        chat_request = Chat(
            messages=[
                Messages(role=MessagesRole.SYSTEM, content=system_prompt),
                Messages(role=MessagesRole.USER, content=user_prompt)
            ],
            temperature=temperature,
            max_tokens=4000
        )
        response = giga.chat(chat_request)
        return response.choices[0].message.content

async def analyze_tender(text: str) -> TenderAnalysisResponse:
    parser = JsonOutputParser(pydantic_object=TenderAnalysisResponse)

    system_prompt = """Ты - ведущий эксперт по госзакупкам РФ (44-ФЗ и 223-ФЗ) в сфере IT.

ОБЯЗАТЕЛЬНО ИЩИ СЛЕДУЮЩИЕ МАРКЕРЫ:
1. ТИП ЗАКУПКИ: 44-ФЗ или 223-ФЗ, способ закупки
2. ОКПД2: коды 62.xx, 63.xx, 26.xx - это IT
3. ИМПОРТОЗАМЕЩЕНИЕ: Реестр российского ПО, Минцифры, ЕАЭС, ПП РФ 1236
4. НАЦРЕЖИМ: ПП РФ 878, страна происхождения
5. ЛИЦЕНЗИИ: ФСТЭК, ФСБ, гостайна, СЗИ, шифрование
6. ОПЫТ: не менее N контрактов, исполненные договоры
7. КРАСНЫЕ ФЛАГИ: заточка под вендора, нереалистичные сроки

Отвечай СТРОГО в формате JSON по схеме. НЕ ВЫДУМЫВАЙ факты."""

    user_prompt = f"""Проанализируй тендерную документацию:

{text[:20000]}

{parser.get_format_instructions()}"""

    response_text = call_gigachat(system_prompt, user_prompt, temperature=0.1)

    try:
        start = response_text.find("{")
        end = response_text.rfind("}") + 1
        if start >= 0 and end > start:
            json_str = response_text[start:end]
            result = json.loads(json_str)
        else:
            raise ValueError("JSON не найден в ответе")
    except json.JSONDecodeError as e:
        raise Exception(f"Ошибка парсинга JSON: {e}. Ответ: {response_text[:500]}")

    result["raw_text_length"] = len(text)

    return TenderAnalysisResponse(**result)