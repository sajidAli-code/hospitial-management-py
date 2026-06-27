MENU_WIDTH = 52


def print_menu(title, subtitle, options):
    border = "+" + "-" * (MENU_WIDTH - 2) + "+"
    empty_line = "|" + " " * (MENU_WIDTH - 2) + "|"

    print()
    print(border)
    print(empty_line)
    print(f"|{title.center(MENU_WIDTH - 2)}|")
    if subtitle:
        print(f"|{subtitle.center(MENU_WIDTH - 2)}|")
    print(empty_line)
    print("| " + "Option".ljust(8) + "Menu".ljust(MENU_WIDTH - 12) + " |")
    print("| " + "-" * 8 + " " + "-" * (MENU_WIDTH - 13) + " |")

    for key, label in options:
        print("| " + str(key).center(8) + " " + label.ljust(MENU_WIDTH - 13) + " |")

    print(empty_line)
    print(border)
    print()


def menu():
    print_menu(
        "Hospital Management System",
        "Main Menu",
        [
            ("1", "Manage Doctors"),
            ("2", "Manage Patients"),
            ("3", "Manage Appointments"),
            ("4", "Medical History"),
            ("5", "Billing"),
            ("0", "Exit"),
        ],
    )


def doctor_menu():
    print_menu(
        "Doctor Management",
        "Manage doctor records",
        [
            ("1", "Add Doctor"),
            ("2", "View Doctors"),
            ("3", "Doctor Details"),
            ("4", "Update Doctor"),
            ("5", "Delete Doctor"),
            ("0", "Back to Main Menu"),
        ],
    )

def patient_menu():
    print_menu(
        "Patient Management",
        "Manage patient records",
        [
            ("1", "Add Patient"),
            ("2", "View Patients"),
            ("3", "Patient Details"),
            ("4", "Update Patient"),
            ("5", "Delete Patient"),
            ("0", "Back to Main Menu"),
        ],
    )


def appointment_menu():
    print_menu(
        "Appointment Management",
        "Manage appointment records",
        [
            ("1", "Add Appointment"),
            ("2", "View Appointments"),
            ("3", "Appointment Details"),
            ("4", "Update Appointment"),
            ("5", "Delete Appointment"),
            ("0", "Back to Main Menu"),
        ],
    )


def medical_record_menu():
    print_menu(
        "Medical History",
        "Manage patient medical records",
        [
            ("1", "Add Medical Record"),
            ("2", "View Medical Records"),
            ("3", "Medical Record Details"),
            ("4", "Update Medical Record"),
            ("5", "Delete Medical Record"),
            ("0", "Back to Main Menu"),
        ],
    )


def bill_menu():
    print_menu(
        "Billing Management",
        "Manage patient bills",
        [
            ("1", "Add Bill"),
            ("2", "View Bills"),
            ("3", "Bill Details"),
            ("4", "Update Bill"),
            ("5", "Delete Bill"),
            ("0", "Back to Main Menu"),
        ],
    )
