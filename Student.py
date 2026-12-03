class Student:
    count = 0

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        Student.count += 1
        self.number = Student.count
        self.grades = {}

    def display(self):
        print("{}:\t{}".format(self.number, self.name,self.surname ))
        print()
        if len(self.grades) == 0:
            print("\tNo subjects and results have been added")
        else:
            for key in self.grades:
                print("\t{}:\t{}".format(key, self.grades[key]))

            print("\tAverage:\t{}".format(self.calculate_average()))
        print("-" * 50)

    def add_subject_and_mark(self, subject, mark):
        self.grades[subject] = mark

    def calculate_average(self):
        total = 0

        for key in self.grades:
            total += self.grades[key]
        return total/len(self.grades)

#print("{}: {} {}".format(first_student.count, first_student.name, first_student.surname))
#print("{}: {} {}".format(second_student.count, second_student.name, second_student.surname))

class NursingStudent(Student):
    def __init__(self, name, surname, hours):
        self.hours = hours
        super().__init__(name, surname)

    def display_extra(self):
        #self.display()
        super().display()
        print("Hours worked: {}".format(self.hours))
        print("-" * 50)


class EngineeringStudent(Student):
    def __init__(self, name, surname, registered):
        self.registered = registered
        super().__init__(name, surname)

    def display_extra(self):
        #self.display()
        super().display()
        print("Registered: {}".format(self.registered))
        print("-" * 50)



normal_student = Student("John", "Doe")
nursing_student = NursingStudent("Jim", "Doe", 12)
engineering_student = EngineeringStudent("Jane", "Doe", True)

engineering_student.add_subject_and_mark("ENG101", 56)
engineering_student.add_subject_and_mark("MAT201", 73)

normal_student.display()
nursing_student.display_extra()
engineering_student.display_extra()