from salary import calculate_annual_salary, calculate_bonus
from employee import add_employee, view_employees
from storage import load_employees, save_employees

employees = load_employees()
print("""
================================
      EMPLOYEE MANAGEMENT SYSTEM
================================
""")

options = ("add employees", "view employees", "Calculate Salary & Bonus", "Exit")


def check_action(user_selects,employees):
        if user_selects==1:
            add_employee(employees)   
            save_employees(employees)
        elif user_selects==2:
            view_employees(employees)
        elif user_selects==3:
            if not employees:
               print("No employee records found.")
               return True
            for employee in employees:      
                monthly_salary=employee['salary']
                bonus_percentage=employee['bonus']
                annual_salary = calculate_annual_salary(monthly_salary)
                bonus = calculate_bonus(annual_salary, bonus_percentage)
                print("\nEmployee:", employee['name'])
                print("Annual Salary:", annual_salary)
                print("Annual Bonus:", bonus)
        elif user_selects==4:
            print("Thank you for using Employee Management System!")
            return False
        else:
            print("Invalid choice!")
        return True


while True:
    
    for index, option in enumerate(options, start=1):
        print(f"{index}: {option}") 
    try:
        user_selects=int(input("Please select operation:"))
        should_continue=check_action(user_selects,employees)
    except ValueError:
        print("Please Type number option")

    if not should_continue:
        
        break

 




