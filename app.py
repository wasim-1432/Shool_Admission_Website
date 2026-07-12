from flask import Flask, render_template, request, redirect, session, flash, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)

app.secret_key = "school_admission_secret_key"

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

import os

with app.app_context():
    print(db.engine.url.database)


# =======================
# Database Model
# =======================
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    first_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100), nullable=False)

    dob = db.Column(db.String(20), nullable=False)
    gender = db.Column(db.String(20), nullable=False)

    nationality = db.Column(db.String(50))
    religion = db.Column(db.String(50))
    category = db.Column(db.String(50))

    aadhar = db.Column(db.String(20), unique=True)

    email = db.Column(db.String(120))
    mobile = db.Column(db.String(15), nullable=False)
    alternate_mobile = db.Column(db.String(15))

    address = db.Column(db.String(300))
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    pincode = db.Column(db.String(10))

    applying_class = db.Column(db.String(50))
    previous_school = db.Column(db.String(200))
    previous_class = db.Column(db.String(50))
    academic_year = db.Column(db.String(20))

    father_name = db.Column(db.String(100))
    mother_name = db.Column(db.String(100))
    parent_mobile = db.Column(db.String(15))
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return "<Student %r>" % self.id


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":

            session["user"] = username
            flash("Login Successful!", "success")
            return redirect(url_for("index"))

        else:

            flash("Invalid Username or Password", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():

    session.pop("user", None)

    flash("Logged Out Successfully", "info")

    return redirect(url_for("login"))

# =======================
# Home Page
# =======================
@app.route('/')
def index():

    if "user" not in session:
        return redirect(url_for("login"))

    students = Student.query.order_by(Student.date_created.desc()).all()

    return render_template("index.html", students=students)


# =======================
# Add Student
# =======================
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == 'POST':

        student = Student(

            first_name=request.form['first_name'],
            middle_name=request.form['middle_name'],
            last_name=request.form['last_name'],

            dob=request.form['dob'],
            gender=request.form['gender'],

            nationality=request.form['nationality'],
            religion=request.form['religion'],
            category=request.form['category'],

            aadhar=request.form['aadhaar'],

            email=request.form['email'],
            mobile=request.form['mobile'],
            alternate_mobile=request.form['alternate_mobile'],

            address=request.form['address'],
            city=request.form['city'],
            state=request.form['state'],
            pincode=request.form['pincode'],

            applying_class=request.form['applying_class'],
            previous_school=request.form['previous_school'],
            previous_class=request.form['previous_class'],
            academic_year=request.form['academic_year'],

            father_name=request.form['father_name'],
            mother_name=request.form['mother_name'],
            parent_mobile=request.form['parent_mobile'],

        )

        try:
            db.session.add(student)
            db.session.commit()
            return redirect('/')

        except Exception as e:
            return str(e)

    return render_template("add_student.html")


# =======================
# Update Student
# =======================
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    if "user" not in session:
        return redirect(url_for("login"))

    student = Student.query.get_or_404(id)

    if request.method == "POST":

        student.first_name = request.form['first_name']
        student.middle_name = request.form['middle_name']
        student.last_name = request.form['last_name']

        student.dob = request.form['dob']
        student.gender = request.form['gender']

        student.nationality = request.form['nationality']
        student.religion = request.form['religion']
        student.category = request.form['category']

        student.aadhar = request.form['aadhaar']

        student.email = request.form['email']
        student.mobile = request.form['mobile']
        student.alternate_mobile = request.form['alternate_mobile']

        student.address = request.form['address']
        student.city = request.form['city']
        student.state = request.form['state']
        student.pincode = request.form['pincode']

        student.applying_class = request.form['applying_class']
        student.previous_school = request.form['previous_school']
        student.previous_class = request.form['previous_class']
        student.academic_year = request.form['academic_year']

        student.father_name = request.form['father_name']
        student.mother_name = request.form['mother_name']
        student.parent_mobile = request.form['parent_mobile']

        try:
            db.session.commit()
            return redirect('/')

        except Exception as e:
            return str(e)

    return render_template("update.html", student=student)



# =======================
# Delete Student
# =======================
@app.route('/delete/<int:id>')
def delete(id):

    if "user" not in session:
        return redirect(url_for("login"))

    student = Student.query.get_or_404(id)

    try:
        db.session.delete(student)
        db.session.commit()
        return redirect('/')

    except Exception as e:
        return str(e)


# =======================
# Search Student
# =======================
@app.route('/search', methods=['POST'])
def search():

    keyword = request.form['keyword']

    students = Student.query.filter(
        Student.first_name.contains(keyword) |
        Student.last_name.contains(keyword) |
        Student.mobile.contains(keyword)
    ).all()

    return render_template("index.html", students=students)


# =======================
# Class Wise Students
# =======================

@app.route('/class/<class_name>')
def class_students(class_name):
    if "user" not in session:
        return redirect(url_for("login"))

    students = Student.query.filter_by(applying_class=class_name)\
                    .order_by(Student.first_name.asc()).all()
    
    return render_template('students.html', 
                           students=students, 
                           class_name=class_name)


# =======================
# Print Class Students
# =======================
@app.route('/print/<class_name>')
def print_students(class_name):
    students = Student.query.filter_by(applying_class=class_name)\
                    .order_by(Student.first_name.asc()).all()
    
    total_students = len(students)
    boys = Student.query.filter_by(applying_class=class_name, gender="Male").count()
    girls = Student.query.filter_by(applying_class=class_name, gender="Female").count()

    return render_template(
        "print.html",
        students=students,
        class_name=class_name,
        total_students=total_students,
        boys=boys,
        girls=girls
    )

# =======================
# Create Database
# =======================
with app.app_context():
    db.create_all()


# =======================
# Run Application
# =======================
if __name__ == "__main__":
    app.run(debug=True)