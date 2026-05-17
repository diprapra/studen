from flask import Flask, render_template_string, request, redirect
import json
import os

app = Flask(__name__)

FILE_NAME = "students.json"

# ---------------- Load Data ---------------- #

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
else:
    students = []

# ---------------- Save Data ---------------- #

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# ---------------- HTML ---------------- #

HTML = """

<!DOCTYPE html>
<html>
<head>

    <title>Advanced Student Management System</title>

    <style>

        body{
            font-family: Arial;
            background:#dff6ff;
            margin:0;
            padding:0;
        }

        .title{
            background:#001f54;
            color:white;
            text-align:center;
            padding:20px;
            font-size:30px;
            font-weight:bold;
        }

        .container{
            width:90%;
            margin:auto;
            background:white;
            padding:20px;
            margin-top:20px;
            border-radius:10px;
        }

        input, select{
            width:100%;
            padding:10px;
            margin-top:5px;
            margin-bottom:15px;
            border:1px solid gray;
            border-radius:5px;
        }

        button{
            padding:10px 20px;
            border:none;
            color:white;
            cursor:pointer;
            margin:2px;
            border-radius:5px;
        }

        .green{background:green;}
        .blue{background:blue;}
        .orange{background:orange;}
        .red{background:red;}

        table{
            width:100%;
            border-collapse: collapse;
            margin-top:20px;
        }

        table, th, td{
            border:1px solid gray;
        }

        th{
            background:#001f54;
            color:white;
        }

        th, td{
            padding:10px;
            text-align:center;
        }

        a{
            text-decoration:none;
        }

    </style>

</head>

<body>

<div class="title">
    Advanced Student Management System
</div>

<div class="container">

<h2>Add Student</h2>

<form method="POST" action="/add">

    <input type="text" name="name" placeholder="Student Name" required>

    <input type="text" name="roll" placeholder="Roll Number" required>

    <input type="text" name="course" placeholder="Course Name" required>

    <input type="text" name="mobile" placeholder="Mobile Number" required>

    <input type="text" name="village" placeholder="Village Name" required>

    <input type="text" name="age" placeholder="Age" required>

    <select name="gender" required>
        <option value="">Select Gender</option>
        <option>Male</option>
        <option>Female</option>
        <option>Other</option>
    </select>

    <button class="green" type="submit">
        Add Student
    </button>

</form>

<hr>

<h2>Search Student</h2>

<form method="GET" action="/">

    <input type="text" name="search" placeholder="Search by Name or Roll">

    <button class="blue" type="submit">
        Search
    </button>

</form>

<h2>Student Records</h2>

<table>

<tr>
    <th>Name</th>
    <th>Roll</th>
    <th>Course</th>
    <th>Mobile</th>
    <th>Village</th>
    <th>Age</th>
    <th>Gender</th>
    <th>Actions</th>
</tr>

{% for student in students %}

<tr>

    <td>{{student.Name}}</td>
    <td>{{student.Roll}}</td>
    <td>{{student.Course}}</td>
    <td>{{student.Mobile}}</td>
    <td>{{student.Village}}</td>
    <td>{{student.Age}}</td>
    <td>{{student.Gender}}</td>

    <td>

        <a href="/edit/{{student.Roll}}">
            <button class="orange">
                Update
            </button>
        </a>

        <a href="/delete/{{student.Roll}}">
            <button class="red">
                Delete
            </button>
        </a>

    </td>

</tr>

{% endfor %}

</table>

<h3>Total Students = {{students|length}}</h3>

</div>

</body>
</html>

"""

# ---------------- Home ---------------- #

@app.route("/")
def home():

    search = request.args.get("search")

    if search:
        filtered_students = []

        for student in students:
            if (search.lower() in student["Name"].lower() or
                search.lower() in student["Roll"].lower()):
                filtered_students.append(student)

        return render_template_string(HTML, students=filtered_students)

    return render_template_string(HTML, students=students)

# ---------------- Add Student ---------------- #

@app.route("/add", methods=["POST"])
def add_student():

    name = request.form["name"]
    roll = request.form["roll"]
    course = request.form["course"]
    mobile = request.form["mobile"]
    village = request.form["village"]
    age = request.form["age"]
    gender = request.form["gender"]

    # Duplicate Roll Check

    for student in students:
        if student["Roll"] == roll:
            return "Roll Number already exists!"

    student = {
        "Name": name,
        "Roll": roll,
        "Course": course,
        "Mobile": mobile,
        "Village": village,
        "Age": age,
        "Gender": gender
    }

    students.append(student)

    save_data()

    return redirect("/")

# ---------------- Delete Student ---------------- #

@app.route("/delete/<roll>")
def delete_student(roll):

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            save_data()
            break

    return redirect("/")

# ---------------- Edit Student ---------------- #

@app.route("/edit/<roll>", methods=["GET", "POST"])
def edit_student(roll):

    for student in students:

        if student["Roll"] == roll:

            if request.method == "POST":

                student["Name"] = request.form["name"]
                student["Course"] = request.form["course"]
                student["Mobile"] = request.form["mobile"]
                student["Village"] = request.form["village"]
                student["Age"] = request.form["age"]
                student["Gender"] = request.form["gender"]

                save_data()

                return redirect("/")

            EDIT_HTML = '''

            <h1>Update Student</h1>

            <form method="POST">

                <input type="text" name="name"
                value="{{student.Name}}"><br><br>

                <input type="text" name="course"
                value="{{student.Course}}"><br><br>

                <input type="text" name="mobile"
                value="{{student.Mobile}}"><br><br>

                <input type="text" name="village"
                value="{{student.Village}}"><br><br>

                <input type="text" name="age"
                value="{{student.Age}}"><br><br>

                <select name="gender">

                    <option>{{student.Gender}}</option>
                    <option>Male</option>
                    <option>Female</option>
                    <option>Other</option>

                </select>

                <br><br>

                <button type="submit">
                    Update Student
                </button>

            </form>

            '''

            return render_template_string(
                EDIT_HTML,
                student=student
            )

    return redirect("/")

# ---------------- Run Website ---------------- #

if __name__ == "__main__":
    app.run(debug=True)