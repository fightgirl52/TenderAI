import requests
import os
from dotenv import load_dotenv

load_dotenv()

password = os.getenv("GIGA_PASSWORD")
login = os.getenv("GIGA_LOGIN")

print(f"=== Проверка .env ===")
print(f"GIGA_LOGIN: {login}")
print(f"GIGA_PASSWORD длина: {len(password) if password else 0}")
print(f"GIGA_PASSWORD начало: {password[:30] if password else 'EMPTY'}")
print(f"GIGA_PASSWORD конец: {password[-30:] if password else 'EMPTY'}")
print()

if not password:
    print("❌ GIGA_PASSWORD пустой!")
    exit(1)

# Проверяем, что это base64
import base64
try:
    decoded = base64.b64decode(password).decode('utf-8')
    print(f"✅ Декодированный пароль: {decoded}")
    print(f"   (должен быть формат ClientID:Secret)")
except:
    print("⚠️  Пароль не декодируется как base64")

print()
print("=== Отправка запроса к Сберу ===")

headers = {
    "Authorization": f"Basic {password}",
    "RqUID": "test1234567890123456",
    "Content-Type": "application/x-www-form-urlencoded",
    "Accept": "application/json"
}

print(f"Headers: {headers}")
print()

response = requests.post(
    "https://ngw.devices.sberbank.ru:9443/api/v2/oauth",
    headers=headers,
    data={"scope": "GIGACHAT_API_PERS"},
    verify=False
)

print(f"Status Code: {response.status_code}")
print(f"Response Headers: {dict(response.headers)}")
print(f"Response Body: {response.text}")
print()

if response.status_code == 200:
    print("✅ УСПЕХ! Токен получен!")
    data = response.json()
    print(f"Токен: {data.get('access_token', 'N/A')[:50]}...")
else:
    print(f"❌ ОШИБКА! Код {response.status_code}")
