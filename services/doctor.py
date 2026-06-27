
from utils.handle_json_file import JsonFileHandler
from decorators.jsonToTable import json_table


class DoctorService:
    def __init__(self):
        self.file = JsonFileHandler(
            "storage",
            "doctors.json"
        )

        if self.file.exists() == False:
            self.file.write([])

    def add_doctor(self, doctor):
        self.file.append(doctor.to_dict())

    @json_table
    def get_all_doctors(self):
        return self.file.read()
    
    @json_table
    def get_doctor_by_id(self, doctor_id):
        doctors = self.file.find("id", doctor_id)
        return doctors
    
    def update_doctor(self, doctor_id, updated_data):
        return self.file.update("id", doctor_id, updated_data)
    
    def delete_doctor(self, doctor_id):
        self.file.delete("id", doctor_id)