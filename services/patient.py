from utils.handle_json_file import JsonFileHandler
from decorators.jsonToTable import json_table

class PatientService:

    def __init__(self):
        self.file = JsonFileHandler(
            "storage",
            "patients.json"
        )

        if self.file.exists() == False:
            self.file.write([])

    def add_patient(self, patient):
        self.file.append(patient.to_dict())

    @json_table
    def get_all_patients(self):
        return self.file.read()
    
    @json_table
    def get_patient_by_id(self, patient_id):
        patients = self.file.find("id", patient_id)
        return patients
    
    def update_patient(self, patient_id, updated_data):
        return self.file.update("id", patient_id, updated_data)
    
    def delete_patient(self, patient_id):
        self.file.delete("id", patient_id)
