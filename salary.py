def calculate_annual_salary(monthly_salary):
    if monthly_salary < 0:
        raise ValueError("Monthly salary cannot be negative")
   
    annual_salary = monthly_salary*12
    return annual_salary

def calculate_bonus(annual_salary,percentage):
    
    if percentage <= 0 :
        raise ValueError("Bonus cannot be negative")
    if annual_salary < 0 :
       raise ValueError("Annual salary cannot be negative")
    annual_bonus = (annual_salary*percentage)/100
    return annual_bonus



