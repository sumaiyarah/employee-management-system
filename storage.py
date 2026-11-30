import json 

def save_employees(employees,file_path="data/employee.json"):

    with open(file_path,"w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)

def load_employees(file_path="data/employee.json"):
    try:

        with open(file_path, "r", encoding="utf-8") as file:
            employees=json.load(file)
            return employees
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []