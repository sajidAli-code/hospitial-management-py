from datetime import datetime

from utils.generate_id import generate_id


class BillModel:
    VALID_STATUSES = ("unpaid", "paid", "cancelled")

    def __init__(self, patient_id, appointment_id, amount, billing_date, status):
        self.bill_id = generate_id()
        self.patient_id = patient_id
        self.appointment_id = appointment_id
        self.amount = self.validate_amount(amount)
        self.billing_date = self.validate_date(billing_date)
        self.status = self.validate_status(status)

    @staticmethod
    def validate_amount(amount):
        try:
            amount = float(amount)
        except ValueError as error:
            raise ValueError("Bill amount must be a valid number.") from error

        if amount < 0:
            raise ValueError("Bill amount cannot be negative.")

        return amount

    @staticmethod
    def validate_date(billing_date):
        try:
            datetime.strptime(billing_date, "%Y-%m-%d")
            return billing_date
        except ValueError as error:
            raise ValueError("Billing date must be in YYYY-MM-DD format.") from error

    @classmethod
    def validate_status(cls, status):
        normalized_status = status.strip().lower()
        if normalized_status not in cls.VALID_STATUSES:
            valid_statuses = ", ".join(cls.VALID_STATUSES)
            raise ValueError(f"Bill status must be one of: {valid_statuses}.")
        return normalized_status

    def to_dict(self):
        return {
            "id": self.bill_id,
            "patient_id": self.patient_id,
            "appointment_id": self.appointment_id,
            "amount": self.amount,
            "billing_date": self.billing_date,
            "status": self.status
        }
