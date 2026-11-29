
def add_employee(employees):

    employee_name = input("Please Enter Your Name: ")
    employee_id = int(input("Please Enter Your Employee ID: "))
    employee_salary = int(input("Please Enter the Amount of your MonthlY Salary: "))
    employee_department = input("Which depertment do you work for? ")

    employee_info={
        "name": employee_name,
        "employee_id": employee_id,
        "salary": employee_salary,
        "department": employee_department
    }
    
    employees.append(employee_info)
    print("Employee added successfully!")
   
    

def view_employees(employees):
    if not employees:
       print("No employee records found.")
       return
    for employee in employees:
            print(employee)

employees = []
while True:
    add_employee(employees)
    choice = input("Do you want to add another employee? (yes/no): ")

    if choice.lower() != "yes":
        break

view_employees(employees)