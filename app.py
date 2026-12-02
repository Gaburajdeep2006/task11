from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# Employee records are stored in a Python dictionary.
# The records reset when the app restarts.
employees = {}
next_id = 1


@app.route("/")
def index():
    return render_template("index.html", employees=employees)


@app.route("/add", methods=["POST"])
def add_employee():
    global next_id

    name = request.form.get("name", "").strip()
    department = request.form.get("department", "").strip()
    email = request.form.get("email", "").strip()
    salary = request.form.get("salary", "").strip()

    if not all([name, department, email, salary]):
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index"))

    try:
        salary_value = float(salary)
        if salary_value < 0:
            raise ValueError
    except ValueError:
        flash("Please enter a valid, non-negative salary.", "error")
        return redirect(url_for("index"))

    employees[next_id] = {
        "id": next_id,
        "name": name,
        "department": department,
        "email": email,
        "salary": salary_value
    }
    next_id += 1
    flash("Employee added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/update/<int:employee_id>", methods=["POST"])
def update_employee(employee_id):
    if employee_id not in employees:
        flash("Employee not found.", "error")
        return redirect(url_for("index"))

    name = request.form.get("name", "").strip()
    department = request.form.get("department", "").strip()
    email = request.form.get("email", "").strip()
    salary = request.form.get("salary", "").strip()

    if not all([name, department, email, salary]):
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index"))

    try:
        salary_value = float(salary)
        if salary_value < 0:
            raise ValueError
    except ValueError:
        flash("Please enter a valid, non-negative salary.", "error")
        return redirect(url_for("index"))

    employees[employee_id].update({
        "name": name,
        "department": department,
        "email": email,
        "salary": salary_value
    })
    flash("Employee updated successfully.", "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
    if employees.pop(employee_id, None) is None:
        flash("Employee not found.", "error")
    else:
        flash("Employee deleted successfully.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
