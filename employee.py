
def add_employee(employees):
    while True:
        
        try:
            employee_name = input("Please Enter Your Name: ")

            if not employee_name.strip():
                 print("Employee name cannot be empty.")
                 continue
            
            employee_id = int(input("Please Enter Your Employee ID: "))

            if employee_id <= 0:
                print("Please enter valid id number") 
                continue

            elif any(employee['employee_id'] == employee_id for employee in employees) :
                            print("Duplicate employee id") 
                            continue
            
            employee_salary = float(input("Please Enter the Amount of your Monthly Salary: "))
            if employee_salary <= 0:
                print("Please enter valid salary")   
                continue

            employee_bonus = float(input("How much is your annual bonus %? "))
                        
            if employee_bonus <= 0:
                print("Please enter valid bonus") 
                continue

            employee_department = input("Which depertment do you work for? ")
            
            if not employee_department.strip():
                print("Department can't be empty")
                continue
            
            break

        except ValueError:
           print("Invalid Input. Please input a number")     

    employee_info={
            "name": employee_name,
            "employee_id": employee_id,
            "salary": employee_salary,
            "department": employee_department,
            "bonus": employee_bonus
        }
        
    employees.append(employee_info)
    print("Employee added successfully!")
   
    

def view_employees(employees):
    if not employees:
       print("No employee records found.")
       return
    for employee in employees:
            print(employee)
