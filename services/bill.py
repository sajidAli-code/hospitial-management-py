from utils.handle_json_file import JsonFileHandler
from decorators.jsonToTable import json_table


class BillService:
    def __init__(self):
        self.file = JsonFileHandler(
            "storage",
            "bills.json"
        )

        if self.file.exists() == False:
            self.file.write([])

    def add_bill(self, bill):
        self.file.append(bill.to_dict())

    @json_table
    def get_all_bills(self):
        return self.file.read()

    @json_table
    def get_bill_by_id(self, bill_id):
        bill = self.file.find("id", bill_id)
        return bill

    def update_bill(self, bill_id, updated_data):
        return self.file.update("id", bill_id, updated_data)

    def delete_bill(self, bill_id):
        self.file.delete("id", bill_id)
