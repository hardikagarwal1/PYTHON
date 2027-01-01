# class Student:
#     name = "Karan"
#     def __init__(self):
#         print(self)
#         print("Creating new student in database...")

# s1 = Student()


class Student:
    def __init__(self, fullname):
        self.name = fullname
        print("Creating new student in database...")

s1 = Student("Karan")
print(s1.name) 


