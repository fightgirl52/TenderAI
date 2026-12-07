import requests
import base64
import os
from dotenv import load_dotenv

load_dotenv()

login = os.getenv("GIGA_LOGIN")
password = os.getenv("GIGA_PASSWORD")

print(f"Login: {login}")
print(f"Password length: {len(password) if password else 0}")
print(f"Password starts with: {password[:20] if password else 'EMPTY'}")

if not login or not password:
    print("❌ ОШИБКА: GIGA_LOGIN или GIGA_PASSWORD не заданы в .env!")
    exit(1)

auth_string = f"{login}:{password}"
auth_base64 = base64.b64encode(auth_string.encode()).decode()

headers = {
    "Authorization": f"Basic {auth_base64}",
    "RqUID": "test123",
    "Content-Type": "application/x-www-form-urlencoded",
    "Accept": "application/json"
}

print("\n🔄 Отправляем запрос к Сберу...")
response = requests.post(
    "https://ngw.devices.sberbank.ru:9443/api/v2/oauth",
    headers=headers,
    data={"scope": "GIGACHAT_API_PERS"},
    verify=False
)

print(f"\n📊 Status code: {response.status_code}")
print(f"📄 Response: {response.text}")

if response.status_code == 200:
    print("\n✅ УСПЕХ! Токен получен:")
    data = response.json()
    print(f"Токен: {data.get('access_token', 'N/A')[:50]}...")
    print(f"Истекает через: {data.get('expires_at', 'N/A')} сек")
else:
    print(f"\n❌ ОШИБКА! Код {response.status_code}")
