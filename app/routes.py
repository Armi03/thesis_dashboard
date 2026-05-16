from flask import Blueprint, render_template, request, redirect, url_for
from .db import get_db
from .analytics import calculate_performance

main = Blueprint("main", __name__)

# ---------------- DASHBOARD ----------------
@main.route("/")
def dashboard():
    db = get_db()
    data = calculate_performance(db)

    if not data:
        return render_template("dashboard.html", data=[])

    avg_completion = round(sum(d['completion_rate'] for d in data)/len(data), 2)
    avg_on_time = round(sum(d['on_time_rate'] for d in data)/len(data), 2)
    avg_delay = round(sum(d['avg_delay'] for d in data)/len(data), 2)

    labels = [f"Emp {d['employee_id']}" for d in data]
    completion = [d['completion_rate'] for d in data]

    return render_template(
        "dashboard.html",
        data=data,
        avg_completion=avg_completion,
        avg_on_time=avg_on_time,
        avg_delay=avg_delay,
        labels=labels,
        completion=completion
    )

# ---------------- EMPLOYEES ----------------
@main.route("/employees")
def employees():
    db = get_db()
    employees = db.execute("SELECT * FROM employees").fetchall()
    return render_template("employees.html", employees=employees)

@main.route("/add_employee", methods=["POST"])
def add_employee():
    db = get_db()
    db.execute(
        "INSERT INTO employees (name, role, department, experience) VALUES (?, ?, ?, ?)",
        (request.form['name'], request.form['role'],
         request.form['department'], request.form['experience'])
    )
    db.commit()
    return redirect(url_for("main.employees"))

@main.route("/delete_employee/<int:id>")
def delete_employee(id):
    db = get_db()
    db.execute("DELETE FROM employees WHERE id = ?", (id,))
    db.commit()
    return redirect(url_for("main.employees"))

@main.route("/tasks")
def tasks():
    db = get_db()
    tasks = db.execute("SELECT * FROM tasks").fetchall()
    return render_template("tasks.html", tasks=tasks)

@main.route("/add_task", methods=["POST"])
def add_task():
    db = get_db()
    db.execute("""
        INSERT INTO tasks 
        (employee_id, task_name, priority, assigned_date, due_date, completed_date, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        request.form['employee_id'],
        request.form['task_name'],
        request.form['priority'],
        request.form['assigned_date'],
        request.form['due_date'],
        request.form['completed_date'],
        request.form['status']
    ))
    db.commit()
    return redirect(url_for("main.tasks"))

@main.route("/delete_task/<int:id>")
def delete_task(id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE task_id = ?", (id,))
    db.commit()
    return redirect(url_for("main.tasks"))