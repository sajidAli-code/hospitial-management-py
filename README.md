# Hospital Management System (Python)

A console-based Hospital Management System built with Python. The project manages hospital records through a menu-driven CLI and stores data in JSON files.

## Features

- Manage doctors
- Manage patients
- Manage appointments
- Manage patient medical records
- Manage bills
- Generate short alphanumeric IDs for new records
- Validate appointment dates, times, bill amounts, and allowed statuses
- Display JSON records as readable tables in the terminal
- Persist data locally in the `storage/` directory

## Requirements

- Python 3.10 or newer

This project uses only the Python standard library, so no package installation is required.

## How to Run

From the project root, run:

```bash
python main.py
```

On some systems, you may need:

```bash
python3 main.py
```

Use the numbered menu options to manage records.

## Main Menu

```text
1. Manage Doctors
2. Manage Patients
3. Manage Appointments
4. Medical History
5. Billing
0. Exit
```

Each module supports adding, viewing, viewing details, updating, and deleting records.

## Project Structure

```text
.
|-- main.py
|-- decorators/
|   `-- jsonToTable.py
|-- models/
|   |-- appointment.py
|   |-- bill.py
|   |-- doctor.py
|   |-- medical_record.py
|   `-- patient.py
|-- services/
|   |-- appointment.py
|   |-- bill.py
|   |-- doctor.py
|   |-- medical_record.py
|   `-- patient.py
|-- storage/
|   |-- appointments.json
|   |-- bills.json
|   |-- doctors.json
|   |-- medical_records.json
|   `-- patients.json
`-- utils/
    |-- generate_id.py
    |-- handle_json_file.py
    `-- menu.py
```

## Data Storage

Records are stored as JSON arrays in the `storage/` folder:

- `storage/doctors.json`
- `storage/patients.json`
- `storage/appointments.json`
- `storage/medical_records.json`
- `storage/bills.json`

If a storage file does not exist, the application creates it automatically.

## Validation Rules

- Appointment date: `YYYY-MM-DD`
- Appointment time: `HH:MM` using 24-hour format
- Appointment status: `scheduled`, `completed`, or `cancelled`
- Medical record date: `YYYY-MM-DD`
- Bill amount: valid non-negative number
- Bill status: `unpaid`, `paid`, or `cancelled`

## Notes

- IDs are generated automatically as 6-character uppercase alphanumeric values.
- Data is saved locally, so deleting or editing JSON files directly will affect the application records.
- The Reports option is currently shown in `main.py` but is not included in the main menu options yet.
