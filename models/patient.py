from utils.generate_id import generate_id

class PatientModel:
    def __init__(
        self,
        name,
        age,
        phone,
        address,
        emergency_contact,
        blood_group,
    ):
        self.patient_id = generate_id()
        self.name = name
        self.age = age
        self.phone = phone
        self.address = address
        self.emergency_contact = emergency_contact
        self.blood_group = blood_group

    def to_dict(self):
        return {
            "id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "phone": self.phone,
            "address": self.address,
            "emergency_contact": self.emergency_contact,
            "blood_group": self.blood_group,
        }



        
