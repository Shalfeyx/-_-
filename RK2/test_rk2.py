import unittest
from rk import (
  Department,
  Employee,
  EmployeeDepartment,
  query_1_employees_by_department,
  query_2_high_salary,
  query_3_department_participants,
  query_4_total_salary_by_dept,
)

class TestRK2(unittest.TestCase):
  def setUp(self):
    self.departments = [
      Department(1, "Разработка"),
      Department(2, "Аналитика"),
    ]
    self.employees = [
      Employee(101, "Иванов", 150000, 1),
      Employee(102, "Петров", 120000, 1),
      Employee(103, "Сидорова", 95000, 2),
    ]
    self.links = [
      EmployeeDepartment(101, 1),
      EmployeeDepartment(101, 2),
      EmployeeDepartment(103, 2),
    ]

  def test_query_1_employees_by_department(self):
    result = query_1_employees_by_department(
      self.departments, self.employees, "Разработка"
    )
    self.assertEqual([e.last_name for e in result], ["Иванов", "Петров"])
    unknown = query_1_employees_by_department(
      self.departments, self.employees, "Несуществующий отдел"
    )
    self.assertEqual(unknown, [])

  def test_query_2_high_salary(self):
    result = query_2_high_salary(self.departments, self.employees, 100000)
    self.assertEqual(
      result,
      [
        ("Иванов", 150000, "Разработка"),
        ("Петров", 120000, "Разработка"),
      ],
    )
    empty = query_2_high_salary(self.departments, self.employees, 200000)
    self.assertEqual(empty, [])

  def test_query_3_and_4_many_to_many_and_totals(self):
    participants = query_3_department_participants(
      self.departments, self.employees, self.links, "Аналитика"
    )
    self.assertEqual([e.emp_id for e in participants], [101, 103])

    totals = query_4_total_salary_by_dept(self.departments, self.employees)
    self.assertEqual(totals, {"Разработка": 270000, "Аналитика": 95000})

if __name__ == "__main__":
  unittest.main()