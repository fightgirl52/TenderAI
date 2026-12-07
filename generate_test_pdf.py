from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

def create_test_pdf():
    # Регистрируем шрифт с поддержкой кириллицы
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font_bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    
    if not os.path.exists(font_path):
        print("❌ Шрифт DejaVu не найден. Устанавливаем...")
        os.system("sudo apt-get install -y fonts-dejavu")
    
    pdfmetrics.registerFont(TTFont('DejaVu', font_path))
    pdfmetrics.registerFont(TTFont('DejaVu-Bold', font_bold_path))
    
    c = canvas.Canvas("test_tender.pdf", pagesize=A4)
    w, h = A4
    
    # Заголовок
    c.setFont("DejaVu-Bold", 16)
    c.drawString(2*cm, h - 3*cm, "ТЕХНИЧЕСКОЕ ЗАДАНИЕ")
    c.drawString(2*cm, h - 4*cm, "на поставку программного обеспечения")
    
    # Раздел 1
    c.setFont("DejaVu-Bold", 12)
    c.drawString(2*cm, h - 6*cm, "1. Общие сведения")
    c.setFont("DejaVu", 10)
    c.drawString(2*cm, h - 7*cm, "Заказчик: Министерство цифрового развития")
    c.drawString(2*cm, h - 7.5*cm, "Закон: 44-ФЗ")
    c.drawString(2*cm, h - 8*cm, "Способ закупки: Электронный аукцион")
    c.drawString(2*cm, h - 8.5*cm, "НМЦК: 5 000 000 рублей")
    
    # Раздел 2
    c.setFont("DejaVu-Bold", 12)
    c.drawString(2*cm, h - 10*cm, "2. Требования к ПО")
    c.setFont("DejaVu", 10)
    c.drawString(2*cm, h - 11*cm, "2.1. ПО должно быть включено в Реестр российского ПО")
    c.drawString(2*cm, h - 11.5*cm, "Минцифры (ПП РФ 1236)")
    c.drawString(2*cm, h - 12*cm, "2.2. Код ОКПД2: 62.01.10.000")
    
    # Раздел 3
    c.setFont("DejaVu-Bold", 12)
    c.drawString(2*cm, h - 14*cm, "3. Требования к участнику")
    c.setFont("DejaVu", 10)
    c.drawString(2*cm, h - 15*cm, "3.1. Наличие лицензии ФСТЭК обязательно")
    c.drawString(2*cm, h - 15.5*cm, "3.2. Опыт: не менее 3 исполненных контрактов")
    c.drawString(2*cm, h - 16*cm, "за последние 5 лет на сумму не менее 10 млн рублей")
    
    # Раздел 4
    c.setFont("DejaVu-Bold", 12)
    c.drawString(2*cm, h - 18*cm, "4. Технические требования")
    c.setFont("DejaVu", 10)
    c.drawString(2*cm, h - 19*cm, "4.1. Поддержка не менее 1000 одновременных пользователей")
    c.drawString(2*cm, h - 19.5*cm, "4.2. Интеграция с системами заказчика")
    c.drawString(2*cm, h - 20*cm, "4.3. Срок внедрения: не более 6 месяцев")
    
    # Раздел 5
    c.setFont("DejaVu-Bold", 12)
    c.drawString(2*cm, h - 22*cm, "5. Обеспечение")
    c.setFont("DejaVu", 10)
    c.drawString(2*cm, h - 23*cm, "5.1. Обеспечение заявки: 50 000 рублей")
    c.drawString(2*cm, h - 23.5*cm, "5.2. Обеспечение исполнения контракта: 10% от НМЦК")
    
    c.save()
    print("✅ Тестовый PDF создан: test_tender.pdf")

if __name__ == "__main__":
    create_test_pdf()