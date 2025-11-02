from collections import UserDict
import re

class Field:
    def __init__(self, value: str):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value: str):
        if not value:
            raise ValueError("Назва не може бути пустою")
        super().__init__(value)
        
class Phone(Field):
    def __init__(self, value: str):
        self.value = None
        self.set(value)
        
    def set(self, value: str):
        if not re.fullmatch(r'\d{10}',value):
            raise ValueError("Номер телефону має складатися рівно з 10 цифр")
        self.value = value

class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
    

    def add_phone(self, phone: str):
        self.phones.append(Phone(phone))
        
    def remove_phone(self, phone: str):
        phone_obj = self.find_phone(phone)
        if phone_obj:
            self.phones.remove(phone_obj)
        else:
            raise ValueError(f"Телефон {phone} не знайдено")

    def edit_phone(self, old_phone: str, new_phone: str):
        phone_obj = self.find_phone(old_phone)
        if phone_obj:
            phone_obj.set(new_phone)
        else:
            raise ValueError(f"Телефон {old_phone} не знайдено")

    def find_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Контакне ім'я: {self.name.value}, телефони: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name, None)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
        else:
            raise ValueError(f"Запис з назвою {name} не знайдено")