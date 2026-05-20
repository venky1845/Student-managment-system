from flask  import Flask, request , jsonify
from flask_cors import CORS

import mysql.connector
import re

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Krishna@9949",
    database="student_management"
)
cursor=db.cursor(dictionary=True);

def validate_student(data):

    if not data.get('full_name'):
        return "Full name is required"

    if not data.get('email'):
        return "Email is required"

    if not data.get('phone'):
        return "Phone number is required"

    if not data.get('course'):
        return "Course is required"

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if not re.match(email_pattern, data['email']):
        return "Invalid email format"

    if not data['phone'].isdigit() or len(data['phone']) != 10:
        return "Phone number must be 10 digits"

    return None
@app.route('/api/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    for student in students:
        student["enrolled_on"] = str(student["enrolled_on"]).split(" ")[0]
    return jsonify(students)

@app.route('/api/students', methods=['POST'])
def add_student():
    data=request.json
    error = validate_student(data)
    if error:
        return jsonify({'error': error}), 400
    
    query=""" INSERT INTO STUDENTS (full_name, email, phone,course) VALUES (%s, %s, %s,%s  )"""
    values=(
        data['full_name'],
        data['email'],
        data['phone'],
        data['course']
    );
    cursor.execute(query, values)
    db.commit()
    return jsonify({'message': 'Student added successfully'})

@app.route('/api/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    query="DELETE FROM students WHERE id=%s"
    cursor.execute(query, (id,))
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({'error': 'Student not found'}), 404
    return jsonify({'message': 'Student deleted successfully'})

@app.route('/api/students/<int:id>', methods=['PUT'])
def update_student(id):
    data=request.json
    error = validate_student(data)
    if error:
        return jsonify({'error': error}), 400
    query=""" UPDATE STUDENTS SET full_name=%s, email=%s, phone=%s, course=%s WHERE id=%s"""
    values=(
        data['full_name'],
        data['email'],
        data['phone'],
        data['course'],
        id
    )
    cursor.execute(query, values)
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({'error': 'Student not found'}), 404
    return jsonify({'message': 'Student updated successfully'})

@app.route('/api/students/search')
def search_student():
    q = request.args.get('q')
    if not q:
        return jsonify({'error': 'Search query is required'}), 400

    query = """
    SELECT * FROM students
    WHERE full_name LIKE %s OR course LIKE %s
    """

    search = f"%{q}%"

    cursor.execute(query, (search, search))
    result = cursor.fetchall()

    return jsonify(result)

@app.route('/export')
def export_csv():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    from flask import Response

    def generate():
        yield "id,full_name,email,phone,course,enrolled_on\n"
        for row in students:
            yield f"{row['id']},{row['full_name']},{row['email']},{row['phone']},{row['course']},{row['enrolled_on']}\n"

    return Response(generate(), mimetype='text/csv')


@app.route('/')
def home():
    return app.send_static_file('index.html')


if __name__ == '__main__':
    app.run(debug=True)