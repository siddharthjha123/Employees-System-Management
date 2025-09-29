from flask import Flask, render_template, request, redirect, url_for
from EmployeesManager import EmployeesManager
from Employee import Employee
app = Flask(__name__)
manager = EmployeesManager()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/employees")
def list_employees():
    employees = manager.list_employee()
    return render_template("list_employees.html", employees=employees)

@app.route("/add", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        emp_id = request.form["emp_id"]
        name = request.form["name"]
        role = request.form["role"]
        dept = request.form["dept"]
        age = int(request.form["age"])
        salary = float(request.form["salary"])

        new_emp = Employee(
            emp_id,
            name,
            role,
            dept,
            age,
            salary 
        )

        manager.add_employee(new_emp)
        
        return redirect(url_for("list_employees"))
    
    return render_template("add_employee.html")

@app.route('/delete_employees', methods=['GET','POST'])
def delete_employees():
    if request.method == 'POST':
        age_from = int(request.form['age_from'])
        age_to = int(request.form['age_to'])
        manager.delete_employees_with_age(age_from,age_to)
        return redirect('/employees')
    
    return render_template('delete_employees.html')

@app.route('/find_employee', methods=['GET','POST'])
def find_employee():
    employee = None
    if request.method == 'POST':
        name = request.form['name']
        employee = manager.find_employee_by_name(name)

    return render_template('find_employee.html', employee=employee)

@app.route('/update_salary', methods=['GET','POST'])
def update_salary():
    message = None
    if request.method == 'POST':
        name = request.form['name']
        try:
            salary = float(request.form['salary'])
            emp = manager.find_employee_by_name(name)
            if emp:
                emp.salary = salary
                message = f"Salary updated for {emp.name}"
            else:
                message = "Error : No employee found with that name"
        except ValueError:
            message = "Invalid salary entered"

    return render_template('update_salary.html', message=message)

if __name__ == "__main__":
    app.run(debug=True)