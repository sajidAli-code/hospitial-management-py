import os
import subprocess

from utils.menu import (
    appointment_menu,
    bill_menu,
    doctor_menu,
    medical_record_menu,
    menu,
    patient_menu,
)
from models.doctor import DoctorModel
from services.doctor import DoctorService

from models.patient import PatientModel
from services.patient import PatientService

from models.appointment import AppointmentModel
from services.appointment import AppointmentService

from models.medical_record import MedicalRecordModel
from services.medical_record import MedicalRecordService

from models.bill import BillModel
from services.bill import BillService


def clear_screen():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True, check=False)


def get_input(prompt):
    value = input(prompt)
    clear_screen()
    return value


def pause_screen(message="Press any key to continue..."):
    print()
    print(message, end="", flush=True)

    try:
        import msvcrt
        msvcrt.getch()
        print()
    except ImportError:
        input()

    clear_screen()


def doctor_menu_runner():
    while True:
        doctor_menu()
        choice = get_input("Enter your choice: ")
        doctor_service = DoctorService()
        match choice:
            case "1":
                doctor_details = {
                    "name": get_input("Enter Doctor Name: "),
                    "specialization": get_input("Enter Doctor Specialization: "),
                    "phone": get_input("Enter Doctor Phone: "),
                    "address": get_input("Enter Doctor Address: ")
                }
                doctor = DoctorModel(**doctor_details)
                doctor_service.add_doctor(doctor)
            case "2":
                print(doctor_service.get_all_doctors())
                pause_screen()
                
            case "3":
                doctor_id = get_input("Enter Doctor ID to view details: ")
                print(doctor_service.get_doctor_by_id(doctor_id))
                pause_screen()

            case "4":
                doctor_id = get_input("Enter Doctor ID to view details: ")
                updated_data = {
                    "name": get_input("Enter new Doctor Name: "),
                    "specialization": get_input("Enter new Doctor Specialization: "),
                    "phone": get_input("Enter new Doctor Phone: "),
                    "address": get_input("Enter new Doctor Address: ")
                }
                doctor = DoctorModel(**updated_data)
                doctor_service.update_doctor(doctor_id, doctor.to_dict())
                
            case "5":
                doctor_id = get_input("Enter Doctor ID to delete: ")
                doctor_service.delete_doctor(doctor_id)

            case "0":
                break
            case _:
                print("Invalid choice. Please try again.")

def patient_menu_runner():
    while True:
        patient_menu()
        choice = get_input("Enter your choice: ")
        patient_service = PatientService()
        match choice:
            case "1":
                patient_details = {
                    "name": get_input("Enter Patient Name: "),
                    "age": int(get_input("Enter Patient Age: ")),
                    "phone": get_input("Enter Patient Phone: "),
                    "address": get_input("Enter Patient Address: "),
                    "emergency_contact": get_input("Enter Emergency Contact: "),
                    "blood_group": get_input("Enter Blood Group: ")
                }
                patient = PatientModel(**patient_details)
                patient_service.add_patient(patient)
            case "2":
                print(patient_service.get_all_patients())
                pause_screen()
            case "3":
                patient_id = get_input("Enter Patient ID to view details: ")
                print(patient_service.get_patient_by_id(patient_id))
                pause_screen()
            case "4":
                patient_id = get_input("Enter Patient ID to update: ")
                updated_data = {
                    "name": get_input("Enter new Patient Name: "),
                    "age": int(get_input("Enter new Patient Age: ")),
                    "phone": get_input("Enter new Patient Phone: "),
                    "address": get_input("Enter new Patient Address: "),
                    "emergency_contact": get_input("Enter new Emergency Contact: "),
                    "blood_group": get_input("Enter new Blood Group: ")
                }
                patient = PatientModel(**updated_data)
                patient_service.update_patient(patient_id, patient.to_dict())
            case "5":
                patient_id = get_input("Enter Patient ID to delete: ")
                patient_service.delete_patient(patient_id)
            case "0":
                break
            case _:
                print("Invalid choice. Please try again.")


def get_appointment_details(is_update=False):
    label = "new " if is_update else ""

    while True:
        appointment_details = {
            "patient_id": get_input(f"Enter {label}Patient ID: "),
            "doctor_id": get_input(f"Enter {label}Doctor ID: "),
            "appointment_date": get_input(f"Enter {label}Appointment Date (YYYY-MM-DD): "),
            "appointment_time": get_input(f"Enter {label}Appointment Time (HH:MM): "),
            "status": get_input(f"Enter {label}Appointment Status (scheduled/completed/cancelled): ")
        }

        try:
            return AppointmentModel(**appointment_details)
        except ValueError as error:
            print(error)
            pause_screen()


def appointment_menu_runner():
    while True:
        appointment_menu()
        choice = get_input("Enter your choice: ")
        appointment_service = AppointmentService()
        match choice:
            case "1":
                appointment = get_appointment_details()
                appointment_service.add_appointment(appointment)
            case "2":
                print(appointment_service.get_all_appointments())
                pause_screen()
            case "3":
                appointment_id = get_input("Enter Appointment ID to view details: ")
                print(appointment_service.get_appointment_by_id(appointment_id))
                pause_screen()
            case "4":
                appointment_id = get_input("Enter Appointment ID to update: ")
                updated_data = get_appointment_details(is_update=True).to_dict()
                updated_data.pop("id")
                appointment_service.update_appointment(appointment_id, updated_data)
            case "5":
                appointment_id = get_input("Enter Appointment ID to delete: ")
                appointment_service.delete_appointment(appointment_id)
            case "0":
                break
            case _:
                print("Invalid choice. Please try again.")


def get_medical_record_details(is_update=False):
    label = "new " if is_update else ""

    while True:
        medical_record_details = {
            "patient_id": get_input(f"Enter {label}Patient ID: "),
            "doctor_id": get_input(f"Enter {label}Doctor ID: "),
            "diagnosis": get_input(f"Enter {label}Diagnosis: "),
            "treatment": get_input(f"Enter {label}Treatment: "),
            "record_date": get_input(f"Enter {label}Record Date (YYYY-MM-DD): "),
            "notes": get_input(f"Enter {label}Notes: ")
        }

        try:
            return MedicalRecordModel(**medical_record_details)
        except ValueError as error:
            print(error)
            pause_screen()


def medical_record_menu_runner():
    while True:
        medical_record_menu()
        choice = get_input("Enter your choice: ")
        medical_record_service = MedicalRecordService()
        match choice:
            case "1":
                medical_record = get_medical_record_details()
                medical_record_service.add_medical_record(medical_record)
            case "2":
                print(medical_record_service.get_all_medical_records())
                pause_screen()
            case "3":
                record_id = get_input("Enter Medical Record ID to view details: ")
                print(medical_record_service.get_medical_record_by_id(record_id))
                pause_screen()
            case "4":
                record_id = get_input("Enter Medical Record ID to update: ")
                updated_data = get_medical_record_details(is_update=True).to_dict()
                updated_data.pop("id")
                medical_record_service.update_medical_record(record_id, updated_data)
            case "5":
                record_id = get_input("Enter Medical Record ID to delete: ")
                medical_record_service.delete_medical_record(record_id)
            case "0":
                break
            case _:
                print("Invalid choice. Please try again.")


def get_bill_details(is_update=False):
    label = "new " if is_update else ""

    while True:
        bill_details = {
            "patient_id": get_input(f"Enter {label}Patient ID: "),
            "appointment_id": get_input(f"Enter {label}Appointment ID: "),
            "amount": get_input(f"Enter {label}Bill Amount: "),
            "billing_date": get_input(f"Enter {label}Billing Date (YYYY-MM-DD): "),
            "status": get_input(f"Enter {label}Bill Status (unpaid/paid/cancelled): ")
        }

        try:
            return BillModel(**bill_details)
        except ValueError as error:
            print(error)
            pause_screen()


def bill_menu_runner():
    while True:
        bill_menu()
        choice = get_input("Enter your choice: ")
        bill_service = BillService()
        match choice:
            case "1":
                bill = get_bill_details()
                bill_service.add_bill(bill)
            case "2":
                print(bill_service.get_all_bills())
                pause_screen()
            case "3":
                bill_id = get_input("Enter Bill ID to view details: ")
                print(bill_service.get_bill_by_id(bill_id))
                pause_screen()
            case "4":
                bill_id = get_input("Enter Bill ID to update: ")
                updated_data = get_bill_details(is_update=True).to_dict()
                updated_data.pop("id")
                bill_service.update_bill(bill_id, updated_data)
            case "5":
                bill_id = get_input("Enter Bill ID to delete: ")
                bill_service.delete_bill(bill_id)
            case "0":
                break
            case _:
                print("Invalid choice. Please try again.")


def menu_runner():
    while True:
        menu()
        choice = get_input("Enter your choice: ")
        match choice:
            case "1":
                doctor_menu_runner()
            case "2":
                patient_menu_runner()
            case "3":
                appointment_menu_runner()
            case "4":
                medical_record_menu_runner()
            case "5":
                bill_menu_runner()
            case "6":
                print("Reports")
            case "0":
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Please try again.")  

def main():
    menu_runner()

if __name__ == "__main__":
    main()
