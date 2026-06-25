class Employee:

    def __init__(self, emp_id, name, age, salary):
        self.__emp_id = emp_id
        self.name = name
        self.age = age
        self.__salary = salary

    def __del__(self):
        print(f"{self.name} object deleted")

    # Getter
    def get_salary(self):
        return self.__salary

    # Setter
    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    def display(self):
        print("\nEmployee Details")
        print("ID     :", self.__emp_id)
        print("Name   :", self.name)
        print("Age    :", self.age)
        print("Salary :", self.__salary)


class Manager(Employee):

    def __init__(self, emp_id, name, age, salary, department):
        super().__init__(emp_id, name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department :", self.department)


class Developer(Employee):

    def __init__(self, emp_id, name, age, salary, language):
        super().__init__(emp_id, name, age, salary)
        self.language = language

    def display(self):
        super().display()
        print("Language   :", self.language)


employee = None
manager = None
developer = None

while True:

    print("\n===== Employee Management System =====")
    print("1. Create Employee")
    print("2. Create Manager")
    print("3. Create Developer")
    print("4. Show Employee")
    print("5. Show Manager")
    print("6. Show Developer")
    print("7. Check issubclass")
    print("8. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:

        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Salary: "))

        employee = Employee(emp_id, name, age, salary)
        print("Employee Created")

    elif choice == 2:

        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Salary: "))
        dept = input("Enter Department: ")

        manager = Manager(emp_id, name, age, salary, dept)
        print("Manager Created")

    elif choice == 3:

        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Salary: "))
        lang = input("Enter Language: ")

        developer = Developer(emp_id, name, age, salary, lang)
        print("Developer Created")

    elif choice == 4:

        if employee:
            employee.display()
        else:
            print("No Employee Found")

    elif choice == 5:

        if manager:
            manager.display()
        else:
            print("No Manager Found")

    elif choice == 6:

        if developer:
            developer.display()
        else:
            print("No Developer Found")

    elif choice == 7:

        print("Manager -> Employee :", issubclass(Manager, Employee))
        print("Developer -> Employee :", issubclass(Developer, Employee))

    elif choice == 8:

        print("Program Ended")
        break

    else:
        print("Invalid Choice")