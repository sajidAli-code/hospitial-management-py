from utils.handle_json_file import JsonFileHandler
from decorators.jsonToTable import json_table

class AppointmentService:
    def __init__(self):
        self.file = JsonFileHandler(
            "storage",
            "appointments.json"
        )

        if self.file.exists() == False:
            self.file.write([])
    
    def add_appointment(self, appointment):
        self.file.append(appointment.to_dict())

    @json_table
    def get_all_appointments(self):
        return self.file.read()
    
    @json_table
    def get_appointment_by_id(self, appointment_id):
        appointments = self.file.find("id", appointment_id)
        return appointments
    
    def update_appointment(self, appointment_id, updated_data):
        return self.file.update("id", appointment_id, updated_data)
    
    def delete_appointment(self, appointment_id):
        self.file.delete("id", appointment_id)