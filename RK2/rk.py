class Department:
  def __init__(self, dept_id, name):
    self.dept_id = dept_id
    self.name = name

class Employee:
  def __init__(self, emp_id, last_name, salary, dept_id):
    self.emp_id = emp_id
    self.last_name = last_name
    self.salary = salary
    self.dept_id = dept_id

class EmployeeDepartment:
  def __init__(self, emp_id, dept_id):
    self.emp_id = emp_id
    self.dept_id = dept_id

def build_test_data():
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
  return departments, employees, links

def query_1_employees_by_department(departments, employees, dept_name):
  dept_ids = [d.dept_id for d in departments if d.name == dept_name]
  if not dept_ids:
    return []
  dept_id = dept_ids[0]
  return [e for e in employees if e.dept_id == dept_id]

def query_2_high_salary(departments, employees, min_salary):
  dept_map = {d.dept_id: d.name for d in departments}
  filtered = filter(lambda e: e.salary > min_salary, employees)
  ordered = sorted(filtered, key=lambda e: e.salary, reverse=True)
  return [
    (e.last_name, e.salary, dept_map.get(e.dept_id, "Не указан"))
    for e in ordered
  ]

def query_3_department_participants(departments, employees, links, dept_name):
  dept_ids = [d.dept_id for d in departments if d.name == dept_name]
  if not dept_ids:
    return []
  dept_id = dept_ids[0]
  linked_ids = {link.emp_id for link in links if link.dept_id == dept_id}
  return [e for e in employees if e.emp_id in linked_ids]

def query_4_total_salary_by_dept(departments, employees):
  return {
    d.name: sum(e.salary for e in employees if e.dept_id == d.dept_id)
    for d in departments
  }

def main():
  departments, employees, links = build_test_data()

  print("=== Запрос 1: сотрудники отдела «Разработка» ===")
  for e in query_1_employees_by_department(departments, employees, "Разработка"):
    print(f"ID: {e.emp_id}, Фамилия: {e.last_name}, Зарплата: {e.salary} руб.")

  print("\n=== Запрос 2: сотрудники с зарплатой выше 100000 руб. ===")
  for last_name, salary, dept_name in query_2_high_salary(departments, employees, 100000):
    print(f"Фамилия: {last_name}, Зарплата: {salary} руб., Отдел: {dept_name}")

  print("\n=== Запрос 3 (M:M): участники отдела «Аналитика» ===")
  for e in query_3_department_participants(departments, employees, links, "Аналитика"):
    print(f"ID: {e.emp_id}, Фамилия: {e.last_name}, Основной отдел ID: {e.dept_id}")

  print("\n=== Запрос 4: суммарная зарплата по отделам ===")
  for dept_name, total in query_4_total_salary_by_dept(departments, employees).items():
    print(f"Отдел: {dept_name}, Суммарная зарплата: {total} руб.")

if __name__ == "__main__":
  main()