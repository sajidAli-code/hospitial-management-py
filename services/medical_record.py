from utils.handle_json_file import JsonFileHandler
from decorators.jsonToTable import json_table


class MedicalRecordService:
    def __init__(self):
        self.file = JsonFileHandler(
            "storage",
            "medical_records.json"
        )

        if self.file.exists() == False:
            self.file.write([])

    def add_medical_record(self, medical_record):
        self.file.append(medical_record.to_dict())

    @json_table
    def get_all_medical_records(self):
        return self.file.read()

    @json_table
    def get_medical_record_by_id(self, record_id):
        medical_record = self.file.find("id", record_id)
        return medical_record

    def update_medical_record(self, record_id, updated_data):
        return self.file.update("id", record_id, updated_data)

    def delete_medical_record(self, record_id):
        self.file.delete("id", record_id)
