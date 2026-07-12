from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Student(db.Model):
    __tablename__ = "students"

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
        return f"<Student {self.first_name} {self.last_name}>"