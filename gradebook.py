import json
class Student:
    def __init__(self, name):
        self.name = name
        self.marks = []

    def add_marks(self, mark):
        self.marks.append(mark)

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)


class GradeBook:
    def __init__(self):
        self.students = {}

    def add_student(self, name):
        self.students[name] = Student(name)

    def add_marks(self, name, mark):
        if name in self.students:
            self.students[name].add_marks(mark)
        else:
            print("Student not found")

    def display_students(self):
        for name, student in self.students.items():
            print(name, student.calculate_average())
    def save_to_json(self, filename):
        data = {}

        for name, student in self.students.items():
            data[name] = student.marks

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully")
    def load_from_json(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)

        for name, marks in data.items():
            self.add_student(name)
            for mark in marks:
                self.add_marks(name, mark)

        print("Data loaded successfully")
def main():
    gradebook = GradeBook()

    gradebook.add_student("Rahul")
    gradebook.add_student("Priya")

    gradebook.add_marks("Rahul", 85)
    gradebook.add_marks("Rahul", 90)
    gradebook.add_marks("Priya", 95)

    gradebook.display_students()
    gradebook.save_to_json("gradebook.json")
    new_gradebook = GradeBook()
    new_gradebook.load_from_json("gradebook.json")
    new_gradebook.display_students()
if __name__ == "__main__":
    main()