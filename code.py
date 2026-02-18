# Phone book
class contact:
    phone_directory = []

    def __init__(self, name, number):
        self.name = name
        self.phone_number = number
        contact.phone_directory.append(self)

    def show_contact(self):
        return f"Name: {self.name} , Number: {self.phone_number}"

    @classmethod
    def show_all_contacts(cls):
            if len(cls.phone_directory)==0:
                print("No contacts in the directory")
            else:
                print("All contacts form the directory -->")
                for contact in cls.phone_directory:
                    print(contact.show_contact())

    @classmethod
    def search_contact(cls, search_name):
        for contact in cls.phone_directory:
            if contact.name == search_name:
                return contact.show_contact()

        return f"{search_name} not found"

    @staticmethod
    def validate_phone_number(number):
        if len(number) >=8 and number.isdigit():
            return True
        else:
            return False

n_contacts = int(input("Enter the number of contacts you want to add: "))

for i in range(n_contacts):
    name = input("Enter the name: ")
    phone_number = input("Enter the number: ")
    if contact.validate_phone_number(phone_number):
        contact(name, phone_number)
    else:
        print(f"Invalid phone number for {name}, phone number should contain at least 8 digits and should only contain numbers")

contact.show_all_contacts()




