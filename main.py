from datetime import datetime
from salary import calculate_salary
from people import get_employees

if __name__ == '__main__':
    print(f"Текущая дата: {datetime.now().strftime('%Y-%M-%D %H:  %M:%S')}")
    calculate_salary()
    get_employees()