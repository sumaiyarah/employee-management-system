from storage import save_employees, load_employees


def test_save_employees(tmp_path):

    employees = [
        {
            "name": "Somaya",
            "employee_id": 1234,
            "salary": 50000,
            "department": "IT",
            "bonus": 10
        }
    ]

    file_path = tmp_path / "employee.json"

    save_employees(employees, file_path)

    loaded_data = load_employees(file_path)

    assert loaded_data == employees
    
def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"
    employees = load_employees(file_path)
    assert employees == []

def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"

    file_path.write_text("invalid json content", encoding="utf-8")

    employees = load_employees(file_path)

    assert employees == []
