# Рубежный контроль №1 по курсу ПиК ЯП
# Предметная область: Сотрудник — Отдел
# Выполнил: студент гр. ИУ5-33Б Титов В.С.

class Department:
    """Класс данных «Отдел»."""
    def __init__(self, dept_id, name):
        self.dept_id = dept_id
        self.name = name


class Employee:
    """Класс данных «Сотрудник» (сторона «много»)."""
    def __init__(self, emp_id, last_name, salary, dept_id):
        self.emp_id = emp_id
        self.last_name = last_name
        self.salary = salary      # количественный признак
        self.dept_id = dept_id    # внешний ключ на отдел


class EmployeeDepartment:
    """Связующий класс для связи многие-ко-многим."""
    def __init__(self, emp_id, dept_id):
        self.emp_id = emp_id
        self.dept_id = dept_id


# ------------------ Запросы ------------------

def query_1_employees_by_department(departments, employees, dept_name):
    """Запрос 1: сотрудники указанного отдела (связь 1:M)."""
    target_id = None
    for d in departments:
        if d.name == dept_name:
            target_id = d.dept_id
            break

    if target_id is None:
        return []

    result = []
    for e in employees:
        if e.dept_id == target_id:
            result.append(e)
    return result


def query_2_high_salary(departments, employees, min_salary):
    """Запрос 2: сотрудники с зарплатой выше порога, с названием отдела."""
    dept_name_by_id = {}
    for d in departments:
        dept_name_by_id[d.dept_id] = d.name

    result = []
    for e in employees:
        if e.salary > min_salary:
            dept_name = dept_name_by_id.get(e.dept_id, "Не указан")
            result.append((e.last_name, e.salary, dept_name))
    return result


def query_3_department_participants(departments, employees, links, dept_name):
    """Запрос 3: участники отдела по таблице связей M:M без повторений."""
    target_dept_id = None
    for d in departments:
        if d.name == dept_name:
            target_dept_id = d.dept_id
            break

    if target_dept_id is None:
        return []

    emp_by_id = {}
    for e in employees:
        emp_by_id[e.emp_id] = e

    seen_emp_ids = {}
    result = []
    for link in links:
        if link.dept_id == target_dept_id:
            if link.emp_id not in seen_emp_ids:
                seen_emp_ids[link.emp_id] = True
                emp = emp_by_id.get(link.emp_id)
                if emp is not None:
                    result.append(emp)
    return result


# ------------------ Демонстрация ------------------

def main():
    departments = [
        Department(1, "Разработка"),
        Department(2, "Аналитика"),
        Department(3, "Тестирование"),
    ]

    employees = [
        Employee(101, "Иванов", 150000, 1),
        Employee(102, "Петров", 120000, 1),
        Employee(103, "Сидорова", 95000, 2),
        Employee(104, "Кузнецов", 80000, 3),
        Employee(105, "Смирнов", 110000, 2),
    ]

    links = [
        EmployeeDepartment(101, 1),
        EmployeeDepartment(102, 1),
        EmployeeDepartment(101, 2),
        EmployeeDepartment(103, 2),
        EmployeeDepartment(103, 1),
        EmployeeDepartment(104, 3),
        EmployeeDepartment(105, 2),
    ]

    print("=== Запрос 1: сотрудники отдела «Разработка» ===")
    res1 = query_1_employees_by_department(departments, employees, "Разработка")
    for e in res1:
        print(f"ID: {e.emp_id}, Фамилия: {e.last_name}, Зарплата: {e.salary} руб.")

    print("\n=== Запрос 2: сотрудники с зарплатой выше 100000 руб. ===")
    res2 = query_2_high_salary(departments, employees, 100000)
    for last_name, salary, dept_name in res2:
        print(f"Фамилия: {last_name}, Зарплата: {salary} руб., Отдел: {dept_name}")

    print("\n=== Запрос 3 (M:M): участники отдела «Аналитика» ===")
    res3 = query_3_department_participants(departments, employees, links, "Аналитика")
    for e in res3:
        print(f"ID: {e.emp_id}, Фамилия: {e.last_name}, Основной отдел ID: {e.dept_id}")


if __name__ == "__main__":
    main()