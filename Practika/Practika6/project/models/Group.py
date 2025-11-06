class Group:
    def __init__(self, name):
        self.__name = name
        self.__students = []

    def get_name(self):
        return self.__name

    def add_student(self, student):
        self.__students.append(student)

    def remove_student(self, login):
        self.__students = [s for s in self.__students if s.get_login() != login]

    def get_students(self):
        return self.__students.copy()

    def find_student(self, login):
        for student in self.__students:
            if student.get_login() == login:
                return student
        return None

    def to_dict(self):
        return {
            "name": self.__name,
            "students": [student.to_dict() for student in self.__students]
        }

    @classmethod
    def from_dict(cls, data):
        group = cls(data["name"])
        for student_data in data["students"]:
            student = Student.from_dict(student_data)
            group.add_student(student)
        return group