import hashlib


class Student:
    def __init__(self, login, password, name, group):
        self.__login = login
        self.__password_hash = self.__hash_password(password)
        self.__name = name
        self.__group = group

    @staticmethod
    def __hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password):
        return self.__password_hash == self.__hash_password(password)

    def change_password(self, old_password, new_password):
        if self.check_password(old_password):
            self.__password_hash = self.__hash_password(new_password)
            return True
        return False

    def get_info(self):
        return f"Логин: {self.__login}, Имя: {self.__name}, Группа: {self.__group}"

    def get_login(self):
        return self.__login

    def get_name(self):
        return self.__name

    def get_group(self):
        return self.__group

    def to_dict(self):
        return {
            "login": self.__login,
            "password_hash": self.__password_hash,
            "name": self.__name,
            "group": self.__group
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["login"], "temp", data["name"], data["group"])
        student.__password_hash = data["password_hash"]
        return student