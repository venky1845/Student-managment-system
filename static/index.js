const API = "/api/students";

let editingId = null;

async function loadStudents() {
    try {
        let response = await fetch(API);
        let students = await response.json();

        renderStudents(students);
        updateStats(students);
    } catch (error) {
        console.log("Error loading students", error);
    }
}
function renderStudents(students) {
    let table = document.getElementById("studentTable");
    table.innerHTML = "";

    students.forEach(student => {
        table.innerHTML += `
            <tr>
                <td>${student.full_name}</td>
                <td>${student.email}</td>
                <td>${student.phone}</td>
                <td>${student.course}</td>
                <td>${student.enrolled_on}</td>
                <td>
                    <button onclick="editStudent(${student.id},
                    '${student.full_name}',
                    '${student.email}',
                    '${student.phone}',
                    '${student.course}')">Edit</button>

                    <button onclick="deleteStudent(${student.id})">Delete</button>
                </td>
            </tr>
        `;
    });
}

function updateStats(students) {
    document.getElementById("totalStudents").innerText = students.length;

    let uniqueCourses = [...new Set(students.map(s => s.course))];
    document.getElementById("courseCount").innerText = uniqueCourses.length;
}

document.getElementById("studentForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    let student = {
        full_name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        phone: document.getElementById("phone").value,
        course: document.getElementById("course").value
    };

    if (editingId) {
        await fetch(`${API}/${editingId}`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(student)
        });

        editingId = null;
    } else {
        await fetch(API, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(student)
        });
    }

    this.reset();
    loadStudents();
});

function editStudent(id, name, email, phone, course) {
    editingId = id;

    document.getElementById("name").value = name;
    document.getElementById("email").value = email;
    document.getElementById("phone").value = phone;
    document.getElementById("course").value = course;
}

async function deleteStudent(id) {
    let confirmDelete = confirm("Are you sure you want to delete?");

    if (confirmDelete) {
        await fetch(`${API}/${id}`, {
            method: "DELETE"
        });

        loadStudents();
    }
}

document.getElementById("search").addEventListener("keyup", async function() {
    let query = this.value;

    if (query === "") {
        loadStudents();
        return;
    }

    let response = await fetch(`/api/students/search?q=${query}`);
    let students = await response.json();

    renderStudents(students);
    updateStats(students);
});

loadStudents();