import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Messages, MessagesRole

load_dotenv()

password = os.getenv("GIGA_PASSWORD")
print(f"Длина ключа: {len(password)}")

print("\n=== Подключение через официальную библиотеку ===")

try:
    with GigaChat(
        credentials=password,
        verify_ssl_certs=False,
        scope="GIGACHAT_API_PERS"
    ) as giga:
        print("✅ Подключились к GigaChat!")
        
        response = giga.chat(
            Messages(
                role=MessagesRole.USER,
                content="Привет! Напиши одно слово: ОК"
            )
        )
        
        print(f"\nОтвет GigaChat: {response.choices[0].message.content}")
        print("\n✅ ВСЁ РАБОТАЕТ!")
        
except Exception as e:
    print(f"\n❌ Ошибка: {e}")
