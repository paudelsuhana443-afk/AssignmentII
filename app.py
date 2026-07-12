from flask import Flask, render_template,redirect,request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from datetime import datetime

app= Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:@localhost/intern'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
class Students(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(20))
    course = db.Column(db.String(100))

    applications = db.relationship('Applications', back_populates='student')


class Internships(db.Model):
    __tablename__ = 'internships'

    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(150), nullable=False)
    position = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150))
    duration = db.Column(db.String(50))

    applications = db.relationship('Applications', back_populates='internship')


class Applications(db.Model):
    __tablename__ = 'applications'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'))
    internship_id = db.Column(db.Integer, db.ForeignKey('internships.id'))
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default="Pending")

    student = db.relationship('Students', back_populates='applications')
    internship = db.relationship('Internships', back_populates='applications')

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/students')
def students():
    students = Students.query.all()
    return render_template('student.html', students=students)


@app.route("/internships")
def internships():
    internships = Internship.query.all()
    return render_template("internships.html", internships=internships)

@app.route("/applications")
def applications():
    applications = Application.query.all()
    return render_template("applications.html", applications=applications)

@app.route('/addstudent', methods=['GET','POST'])
def addstudent():
    if request.method == 'POST':
        student = Students(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone'],
            course=request.form['course']
        )

        db.session.add(student)
        db.session.commit()
        return redirect('/students')

    return render_template('addstudent.html')

@app.route('/edit/<int:id>', methods=['GET','POST'])
def updatestudent(id):
    student = Students.query.get_or_404(id)

    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.phone = request.form['phone']
        student.course = request.form['course']

        db.session.commit()
        return redirect('/students')

    return render_template('edit.html', student=student)

@app.route('/deleteuser/<int:id>')
def deleteuser(id):
    user=Users.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return redirect('/students')

if __name__=='__main__':
     with app.app_context():
        db.create_all()
     app.run(debug=True)