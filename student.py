class Student:
    # Class Variable
    total_students = 0

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

        # Increase student count whenever a new object is created
        Student.total_students += 1

    # Instance Method
    def display_details(self):
        print("-" * 30)
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {Student.calculate_grade(self.marks)}")
        print("-" * 30)

    # Static Method
    @staticmethod
    def calculate_grade(marks):
        if 90 <= marks <= 100:
            return "A+"
        elif 80 <= marks <= 89:
            return "A"
        elif 70 <= marks <= 79:
            return "B"
        elif 60 <= marks <= 69:
            return "C"
        elif 40 <= marks <= 59:
            return "D"
        else:
            return "Fail"

    # Class Method
    @classmethod
    def get_total_students(cls):
        return cls.total_students