from datetime import datetime

from utils.generate_id import generate_id


class AppointmentModel:
    VALID_STATUSES = ("scheduled", "completed", "cancelled")

    def __init__(self, patient_id, doctor_id, appointment_date, appointment_time, status):
        self.appointment_id = generate_id()
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = self.validate_date(appointment_date)
        self.appointment_time = self.validate_time(appointment_time)
        self.status = self.validate_status(status)

    @staticmethod
    def validate_date(appointment_date):
        try:
            datetime.strptime(appointment_date, "%Y-%m-%d")
            return appointment_date
        except ValueError as error:
            raise ValueError("Appointment date must be in YYYY-MM-DD format.") from error

    @staticmethod
    def validate_time(appointment_time):
        try:
            datetime.strptime(appointment_time, "%H:%M")
            return appointment_time
        except ValueError as error:
            raise ValueError("Appointment time must be in HH:MM 24-hour format.") from error

    @classmethod
    def validate_status(cls, status):
        normalized_status = status.strip().lower()
        if normalized_status not in cls.VALID_STATUSES:
            valid_statuses = ", ".join(cls.VALID_STATUSES)
            raise ValueError(f"Appointment status must be one of: {valid_statuses}.")
        return normalized_status

    def to_dict(self):
        return {
            "id": self.appointment_id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "appointment_date": self.appointment_date,
            "appointment_time": self.appointment_time,
            "status": self.status
        }
