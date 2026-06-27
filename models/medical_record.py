from datetime import datetime

from utils.generate_id import generate_id


class MedicalRecordModel:
    def __init__(self, patient_id, doctor_id, diagnosis, treatment, record_date, notes):
        self.record_id = generate_id()
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.diagnosis = diagnosis
        self.treatment = treatment
        self.record_date = self.validate_date(record_date)
        self.notes = notes

    @staticmethod
    def validate_date(record_date):
        try:
            datetime.strptime(record_date, "%Y-%m-%d")
            return record_date
        except ValueError as error:
            raise ValueError("Record date must be in YYYY-MM-DD format.") from error

    def to_dict(self):
        return {
            "id": self.record_id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "diagnosis": self.diagnosis,
            "treatment": self.treatment,
            "record_date": self.record_date,
            "notes": self.notes
        }
