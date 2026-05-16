import pickle
import os
from googleapiclient.discovery import build

class GoogleCRMService:
    def __init__(self):
        with open('token.pickle', 'rb') as token:
            self.creds = pickle.load(token)
        self.drive_service = build('drive', 'v3', credentials=self.creds)
        self.sheets_service = build('sheets', 'v4', credentials=self.creds)

    def create_report_spreadsheet(self, title):
        file_metadata = {
            'name': title,
            'mimeType': 'application/vnd.google-apps.spreadsheet'
        }
        file = self.drive_service.files().create(body=file_metadata, fields='id').execute()
        return file.get('id')

    def write_data(self, spreadsheet_id, range_name, values):
        body = {'values': values}
        self.sheets_service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id, range=range_name,
            valueInputOption='RAW', body=body).execute()