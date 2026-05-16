import requests
from google_service import GoogleCRMService

def fill_data():
    # Генерируем тестовых клиентов через API в Докере
    sample_clients = [
        ("Алексей Х", "Active"), 
        ("Иван Иванов", "New"), 
        ("Мария Сидорова", "In Progress")
    ]
    for name, status in sample_clients:
        requests.post("http://localhost:8000/clients/", json={"name": name, "status": status})
    print("✅ Данные сгенерированы в БД")

def export_to_google():
    # Получаем данные из API
    response = requests.get("http://localhost:8000/clients/")
    clients = response.json()
    
    google = GoogleCRMService()
    sheet_id = google.create_report_spreadsheet("Итоговый отчет CRM")
    
    # Формируем таблицу: заголовки + данные
    values = [["ID", "ФИО Клиента", "Статус"]] + clients
    
    # ИСПОЛЬЗУЕМ "A1" вместо "Sheet1!A1" для универсальности
    google.write_data(sheet_id, "A1", values)
    
    print(f"✅ Отчет успешно выгружен!")
    print(f"🔗 Ссылка: https://docs.google.com/spreadsheets/d/{sheet_id}")

if __name__ == "__main__":
    try:
        fill_data()
        export_to_google()
    except Exception as e:
        print(f"❌ Ошибка: {e}")