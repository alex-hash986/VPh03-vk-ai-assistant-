import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# Эти права доступа (Scopes) позволят вашей CRM создавать файлы и редактировать таблицы
SCOPES = [
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/spreadsheets'
]

def run_auth():
    creds = None
    # Проверяем, не авторизовались ли мы ранее
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
            
    # Если токена нет или он устарел — запускаем процесс входа через браузер
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('client_secret.json'):
                print("❌ ОШИБКА: Файл client_secret.json не найден! Скачайте его из Google Console.")
                return

            flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Сохраняем результат в файл token.pickle
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
            print("✅ УСПЕХ: Файл token.pickle создан! Теперь доступ к Google открыт.")

if __name__ == '__main__':
    run_auth()