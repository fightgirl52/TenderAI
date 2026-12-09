import streamlit as st
import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

st.set_page_config(page_title="TenderAI", page_icon="🏛️", layout="wide")
st.title("🏛️ TenderAI: IT")
st.markdown("ИИ-анализ тендерной документации + чек-лист готовности")

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")

if "company_profile" not in st.session_state:
    st.session_state.company_profile = None
if "match_result" not in st.session_state:
    st.session_state.match_result = None

# ========== ШАГ 1: ИНН ==========
st.header("Шаг 1. ИНН компании")
inn_input = st.text_input("ИНН компании", placeholder="7707083893", max_chars=12, key="inn_input")

if st.button("🔍 Загрузить профиль", key="btn_load_profile"):
    if inn_input:
        try:
            resp = requests.get(f"{backend_url}/api/company/{inn_input}", timeout=10)
            if resp.status_code == 200:
                st.session_state.company_profile = resp.json()
                st.success(f"✅ {st.session_state.company_profile['name']}")
                st.rerun()
            else:
                st.error(f"Ошибка: {resp.json().get('detail')}")
        except Exception as e:
            st.error(f"Ошибка подключения: {e}")

# ========== УТОЧНИТЬ ДАННЫЕ ==========
if st.session_state.company_profile:
    with st.expander("📝 Уточнить данные", expanded=False):
        c1, c2 = st.columns(2)
        with c1:
            st.session_state.company_profile["has_fstec_license"] = st.checkbox(
                "Лицензия ФСТЭК",
                value=st.session_state.company_profile.get("has_fstec_license", False),
                key="cb_fstec"
            )
            st.session_state.company_profile["has_fsb_license"] = st.checkbox(
                "Лицензия ФСБ",
                value=st.session_state.company_profile.get("has_fsb_license", False),
                key="cb_fsb"
            )
        with c2:
            st.session_state.company_profile["software_in_registry"] = st.checkbox(
                "ПО в Реестре Минцифры",
                value=st.session_state.company_profile.get("software_in_registry", False),
                key="cb_registry"
            )
            st.session_state.company_profile["has_mintsifry_registry"] = st.checkbox(
                "В реестре IT Минцифры",
                value=st.session_state.company_profile.get("has_mintsifry_registry", False),
                key="cb_mintsifry"
            )

st.markdown("---")

# ========== ШАГ 2: ЗАГРУЗКА PDF + СТАТУС + ДЕДЛАЙН ==========
st.header("Шаг 2. Данные закупки")

c1, c2 = st.columns(2)
with c1:
    tender_status = st.selectbox(
        "📌 Статус закупки",
        options=["Подача заявок", "Повторный конкурс", "Завершена (для анализа)"],
        index=0,
        key="tender_status"
    )
with c2:
    deadline = st.date_input(
        "⏰ Дедлайн подачи заявок",
        value=datetime.now() + timedelta(days=7),
        key="tender_deadline"
    )

uploaded_file = st.file_uploader("📄 PDF с документацией закупки", type=['pdf'], key="pdf_uploader")

if uploaded_file:
    st.success(f"✅ {uploaded_file.name} ({uploaded_file.size / 1024:.1f} KB)")

st.markdown("---")

# ========== ШАГ 3: АНАЛИЗ ==========
st.header("Шаг 3. Анализ")

if uploaded_file and st.session_state.company_profile:
    if st.button("🚀 Анализировать", type="primary", key="btn_analyze"):
        with st.spinner("🤖 ИИ анализирует документ..."):
            try:
                files = {'file': (uploaded_file.name, uploaded_file.getvalue(), 'application/pdf')}
                data = {
                    'inn': st.session_state.company_profile['inn'],
                    'has_fstec_license': st.session_state.company_profile.get('has_fstec_license', False),
                    'has_fsb_license': st.session_state.company_profile.get('has_fsb_license', False),
                    'has_mintsifry_registry': st.session_state.company_profile.get('has_mintsifry_registry', False),
                    'software_in_registry': st.session_state.company_profile.get('software_in_registry', False),
                    'experience_contracts_count': 0,
                    'experience_total_sum': 0.0,
                    'tender_status': tender_status,
                    'deadline': deadline.isoformat(),
                }
                resp = requests.post(f"{backend_url}/api/match", files=files, data=data, timeout=90)

                if resp.status_code == 200:
                    st.session_state.match_result = resp.json()
                    st.success("✅ Анализ завершен!")
                    st.rerun()
                else:
                    st.error(f"Ошибка: {resp.json().get('detail', resp.text)}")
            except Exception as e:
                st.error(f"Ошибка: {e}")

# ========== РЕЗУЛЬТАТЫ ==========
if st.session_state.match_result:
    match = st.session_state.match_result

    # Блок с дедлайном
    if 'deadline' in match:
        deadline_dt = datetime.fromisoformat(match['deadline'])
        days_left = (deadline_dt - datetime.now()).days
        if days_left > 0:
            st.info(f"⏰ До конца подачи заявок: **{days_left} дн.** ({deadline_dt.strftime('%d.%m.%Y')})")
        elif days_left == 0:
            st.warning(f"⚠️ Сегодня последний день подачи! ({deadline_dt.strftime('%d.%m.%Y')})")
        else:
            st.error(f"🚫 Дедлайн прошёл {abs(days_left)} дн. назад")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("ГОТОВНОСТЬ", f"{match['readiness_score']}%")
    with col2:
        st.metric("БЛОКЕРЫ", len(match['blockers']))
    with col3:
        st.metric("РЕКОМЕНДАЦИЯ", "✅" if match['readiness_score'] >= 70 else "⚠️")

    st.info(f"**{match['recommendation']}**")

    if match['blockers']:
        st.subheader("🚫 Критические блокеры")
        for b in match['blockers']:
            st.error(b)

    if match['ready_items']:
        st.subheader("✅ Что уже есть")
        for r in match['ready_items']:
            st.success(r)

    if match['to_prepare_items']:
        st.subheader("📋 Что нужно подготовить")
        for t in match['to_prepare_items']:
            st.warning(t)

elif not st.session_state.company_profile:
    st.info("👆 Введите ИНН компании")
elif not uploaded_file:
    st.info("👆 Загрузите PDF с тендерной документацией")

st.markdown("---")
st.markdown("*TenderAI MVP v0.4 — Powered by GigaChat*")