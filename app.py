class Student:
    def __init__(self, name: str, age: int, grade: str):
        self.name = name
        self.age = age
        self.grade = grade
        self.marks = []

    def add_mark(self, mark: float):
        if 0 <= mark <= 12:
            self.marks.append(mark)
        else:
            print("Оцінка має бути від 0 до 12")

    def average_mark(self):
        if not self.marks:
            return 0
        return round(sum(self.marks) / len(self.marks), 2)

    def get_profile(self):
        return (
            f"Учень: {self.name}\n"
            f"Вік: {self.age}\n"
            f"Клас: {self.grade}\n"
            f"Середній бал: {self.average_mark()}\n"
            f"{'-' * 30}"
        )


# Тестування програми
student1 = Student("Іван Петренко", 14, "8-А")
student2 = Student("Марія Коваль", 15, "9-Б")
student3 = Student("Олег Шевченко", 13, "7-В")

student1.add_mark(10)
student1.add_mark(11)
student1.add_mark(9)

student2.add_mark(12)
student2.add_mark(10)

student3.add_mark(8)
student3.add_mark(7)
student3.add_mark(9)

students = [student1, student2, student3]

for student in students:
    print(student.get_profile())
