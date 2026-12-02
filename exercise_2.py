class Student:
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades
    def add_grade(self, grade):
        self.grades.append(grade)
    def get_average(self):
        if len(self.grades) < 1:
            return("No grades available")
        else:
            return sum(self.grades) / len(self.grades)
    def display_info(self):
        print(f"Name: {self.name}, Student ID: {self.student_id}, Average Grade: {self.get_average()}")

student_1 = Student("Kevin", "s55930234", [])

student_1.add_grade(85)
student_1.add_grade(90)
student_1.add_grade(75)
student_1.add_grade(85)
student_1.display_info()