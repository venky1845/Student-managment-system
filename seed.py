import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Krishna@9949",
    database="student_management"
)

cursor = db.cursor()

students = [
    ("Venky", "venky1@gmail.com", "9876543210", "Python"),
    ("Rahul", "rahul@gmail.com", "9876543211", "Java"),
    ("Asha", "asha@gmail.com", "9876543212", "DevOps"),
    ("Kiran", "kiran@gmail.com", "9876543213", "Testing"),
    ("Ravi", "ravi@gmail.com", "9876543214", "Cloud"),
    ("Meena", "meena@gmail.com", "9876543215", "Python"),
    ("Arjun", "arjun@gmail.com", "9876543216", "Java"),
    ("Priya", "priya@gmail.com", "9876543217", "DevOps"),
    ("Sneha", "sneha@gmail.com", "9876543218", "Testing"),
    ("Ajay", "ajay@gmail.com", "9876543219", "Cloud")
]

query = """
INSERT INTO students(full_name,email,phone,course)
VALUES(%s,%s,%s,%s)
"""

cursor.executemany(query, students)
db.commit()

print("10 sample students inserted")