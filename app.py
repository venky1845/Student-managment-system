from flask  import Flask, request , jsonify
from flask_cors import CORS

import mysql.connector

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Krishna@9949",
    database="student_management"
)
cursor=db.cursor(dictionary=True);

@app.route('/api/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return jsonify(students)

@app.route('/api/students', methods=['POST'])
def add_student():
    data=request.json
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
    return jsonify({'message': 'Student deleted successfully'})

@app.route('/api/students/<int:id>', methods=['PUT'])
def update_student(id):
    data=request.json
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
    return jsonify({'message': 'Student updated successfully'})

@app.route('/api/students/search')
def search_student():
    q = request.args.get('q')

    query = """
    SELECT * FROM students
    WHERE full_name LIKE %s OR course LIKE %s
    """

    search = f"%{q}%"

    cursor.execute(query, (search, search))
    result = cursor.fetchall()

    return jsonify(result)


@app.route('/')
def home():
    return app.send_static_file('index.html')


if __name__ == '__main__':
    app.run(debug=True)