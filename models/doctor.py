from utils.generate_id import generate_id

class DoctorModel:
    def __init__(self, name, specialization, phone, address):
        self.doctor_id = generate_id()
        self.name = name
        self.specialization = specialization
        self.phone = phone
        self.address = address
    
    def to_dict(self):
        return {
            "id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "phone": self.phone,
            "address": self.address
        }