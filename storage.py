import json 

def save_employees(employees):

    with open("data/employee.json","w") as file:
        json.dump(employees, file, indent=4)

def load_employees():
    try:

        with open("data/employee.json", "r") as file:
            employees=json.load(file)
            return employees
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []