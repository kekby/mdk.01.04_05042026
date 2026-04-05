logs = [
    "192.168.1.1 2023-10-01 10:00:00 200",
    "192.168.1.2 2023-10-01 10:05:00 404",
    "192.168.3.1 2023-10-01 10:10:00 500",
    "10.0.0.1 2023-10-01 10:15:00 200",
    "192.168.1.2 2023-10-01 10:20:00 200"
]

from collections import Counter
from datetime import datetime

ips = [log.split()[0] for log in logs]

unique_ips = set(ips)

statuses = [log.split()[-1] for log in logs]
status_counts = dict(Counter(statuses))

times = [
    datetime.strptime(" ".join(log.split()[1:3]), "%Y-%m-%d %H:%M:%S")
    for log in logs
]

earliest = min(times)
latest = max(times)

print("Решение задачи 1:")
print("-------------------")
print("IP-адреса:", ips)
print("Уникальные IP:", unique_ips)
print("Статусы:", status_counts)
print("Самое раннее время:", earliest)
print("Самое позднее время:", latest)
print("-------------------")


orders = [
    (101, "Python для начинающих"),
    (101, "Алгоритмы и структуры данных"),
    (102, "Чистый код"),
    (101, "Python для начинающих"),
    (103, "Искусство программирования"),
    (102, "Python для начинающих"),
    (103, "Чистый код"),
    (101, "Грокаем алгоритмы"),
    (102, "Грокаем алгоритмы"),
    (103, "Алгоритмы и структуры данных"),
    (102, "Чистый код"),
    (104, "Python для начинающих")
]

user_books = {}

for order in orders:
    user_id = order[0]
    book = order[1]

    if user_id not in user_books:
        user_books[user_id] = set()

    user_books[user_id].add(book)

max_user = None
max_count = 0

for user_id in user_books:
    count = len(user_books[user_id])

    if count > max_count:
        max_count = count
        max_user = user_id

print("Решение задачи 2:")
print("-------------------")
print("Словарь user_books:")
print(user_books)
print("Пользовательс максимальным количеством уникальных книг:")
print("user_id:", max_user)
print("количество книг:", max_count)
print("-------------------")


tree = {
    'name': '/',
    'meta': {},
    'type': 'directory',
    'children': [
        {
            'name': 'eTc',
            'meta': {},
            'type': 'directory',
            'children': [
                {
                    'name': 'NgiNx',
                    'meta': {'size': 4000},
                    'type': 'directory',
                    'children': [],
                },
                {
                    'name': 'CONSUL',
                    'meta': {},
                    'type': 'directory',
                    'children': [
                        {
                            'name': 'config.json',
                            'type': 'file',
                        },
                    ],
                },
            ],
        },
        {'name': 'hosts', 'type': 'file', 'meta': {}},
    ],
}


def make_files_upper(node):
    if node['type'] == 'file':
        node['name'] = node['name'].upper()
    else:
        for child in node['children']:
            make_files_upper(child)


make_files_upper(tree)


print("Решение задачи 3:")
print("-------------------")
print(tree)
print("-------------------")

class Dog:
    def __init__(self, name=None, breed=None, age=None):
        self.name = name
        self.breed = breed
        self.age = age


dog1 = Dog("Бобик", "Дворняга", 3)

print("Решение задачи 4:")
print("-------------------")
print(dog1.name, dog1.breed, dog1.age)

dog1.name = "Шарик"
dog1.breed = "Пудель"
dog1.age = 4

print("После изменения:")
print(dog1.name, dog1.breed, dog1.age)
print("-------------------")


print("Решение задачи 5:")
print("-------------------")

employees = [
    {"name": "Анна Смирнова", "department": "IT", "salary": 120000, "age": 28, "experience": 5},
    {"name": "Иван Петров", "department": "Sales", "salary": 95000, "age": 35, "experience": 10},
    {"name": "Мария Иванова", "department": "HR", "salary": 85000, "age": 42, "experience": 15},
    {"name": "Дмитрий Сидоров", "department": "IT", "salary": 150000, "age": 31, "experience": 7},
    {"name": "Елена Козлова", "department": "Sales", "salary": 110000, "age": 29, "experience": 6},
    {"name": "Сергей Михайлов", "department": "IT", "salary": 90000, "age": 24, "experience": 2},
    {"name": "Ольга Новикова", "department": "HR", "salary": 95000, "age": 38, "experience": 12},
    {"name": "Алексей Федоров", "department": "Sales", "salary": 130000, "age": 33, "experience": 8},
    {"name": "Татьяна Морозова", "department": "IT", "salary": 140000, "age": 36, "experience": 9},
    {"name": "Константин Васильев", "department": "Sales", "salary": 88000, "age": 26, "experience": 3},
    {"name": "Наталья Павлова", "department": "HR", "salary": 105000, "age": 45, "experience": 18},
    {"name": "Максим Соколов", "department": "IT", "salary": 160000, "age": 29, "experience": 6}
]

by_salary = sorted(employees, key=lambda emp: emp["salary"], reverse=True)

print("По зарплате:")
print(by_salary)

by_age = sorted(employees, key=lambda emp: emp["age"])
print("По возрасту:")
print(by_age)

print("-------------------")