
class Employee:
    def __init__(self, name, salary):
      
        self.name = name
        self.salary = salary

    def display(self):
       
        print("Employee Name: ",{self.name})
        print("Salary: ",{self.salary})

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        self.team_size = team_size

    def display(self):
       print("Team Size: ",{self.team_size})


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming Language: ",{self.programming_language})


if __name__ == "__main__":
    e1 = Employee("ali", 45000)
    m1 = Manager("zahra ", 90000, team_size=8)
    d1 = Developer("kainat", 70000, programming_language="Python")

    e1.display()
    print()
    m1.display()
    print()
    d1.display()
    print()

