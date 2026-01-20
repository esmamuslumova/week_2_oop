class PERSON:
    def __init__(self, name, age):
        self.name = name
        self.age = age
class STUDENT(PERSON):
    def __init__(self, name, age, student_id, grade_list):
        super().__init__(name, age)
        self.student_id = student_id
        self.grade_list = grade_list
    def add_grade(self, grade):
        self.grade_list.append(grade)
    def get_average_grade(self):
        if not self.grade_list:
            return 0
        return sum(self.grade_list) / len(self.grade_list)
class TEACHER(PERSON):
    def __init__(self, name, age, subject, years_of_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_of_experience = years_of_experience
    def introduce(self):
        return f"My name is {self.name}, I teach {self.subject} and have {self.years_of_experience} years of experience."

s1 = STUDENT("Esma", 16, "S12345", [85, 90, 98])
s1.add_grade(92)
s1.add_grade(88)
print(f"Student: {s1.name}; Average Grade: {s1.get_average_grade()}")
t1 = TEACHER("Ms. Brown", 40, "Mathematics", 15)
print(t1.introduce())
