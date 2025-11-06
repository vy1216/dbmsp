from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_bcrypt import Bcrypt
import os
from datetime import date
from forms import EditProfileForm

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gym.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Models
class Admin(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

class Member(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    contact = db.Column(db.String(20))
    weight = db.Column(db.Float)
    height = db.Column(db.Float)
    bmi = db.Column(db.Float)
    join_date = db.Column(db.Date)
    plan_id = db.Column(db.Integer, db.ForeignKey('membership_plan.id'))
    trainer_id = db.Column(db.Integer, db.ForeignKey('trainer.id'))
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), default='active')

class Trainer(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    expertise = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True, nullable=False)
    contact = db.Column(db.String(20))
    salary = db.Column(db.Float)
    available_time = db.Column(db.String(100))
    password = db.Column(db.String(100), nullable=False)

class MembershipPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    duration_months = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

# ... (rest of the models are the same)

@login_manager.user_loader
def load_user(user_id):
    if user_id is None or '_' not in user_id:
        return None
    role, id = user_id.split('_')
    id = int(id)
    if role == 'admin':
        return Admin.query.get(id)
    elif role == 'trainer':
        return Trainer.query.get(id)
    elif role == 'member':
        return Member.query.get(id)
    return None

class User(UserMixin):
    def __init__(self, user_obj, role):
        self.user_obj = user_obj
        self.role = role

    def get_id(self):
        return f"{self.role}_{self.user_obj.id}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        age = request.form.get('age')
        gender = request.form.get('gender')
        contact = request.form.get('contact')

        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('signup'))

        existing_user = Member.query.filter_by(email=email).first()
        if existing_user:
            flash('Email address already exists.', 'danger')
            return redirect(url_for('signup'))

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        new_member = Member(
            name=name,
            email=email,
            password=hashed_password,
            age=int(age) if age else None,
            gender=gender,
            contact=contact,
            join_date=date.today()
        )
        db.session.add(new_member)
        db.session.commit()

        flash('Your account has been created! You are now able to log in.', 'success')
        return redirect(url_for('login'))
    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        user = None
        user_obj = None
        if role == 'admin':
            user_obj = Admin.query.filter_by(email=email).first()
        elif role == 'trainer':
            user_obj = Trainer.query.filter_by(email=email).first()
        else: #member
            user_obj = Member.query.filter_by(email=email).first()

        if user_obj and bcrypt.check_password_hash(user_obj.password, password):
            user = User(user_obj, role)
            login_user(user)
            if role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif role == 'trainer':
                return redirect(url_for('trainer_dashboard'))
            else:
                return redirect(url_for('member_dashboard'))
        else:
            flash('Login Unsuccessful. Please check email and password', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if current_user.role != 'admin':
        return redirect(url_for('login'))
    return render_template('admin_dashboard.html')

@app.route('/trainer/dashboard')
@login_required
def trainer_dashboard():
    if current_user.role != 'trainer':
        return redirect(url_for('login'))
    return render_template('trainer_dashboard.html')

@app.route('/member/dashboard')
@login_required
def member_dashboard():
    if current_user.role != 'member':
        return redirect(url_for('login'))
    return render_template('member_dashboard.html')

@app.route('/member/edit_profile', methods=['GET', 'POST'])
@login_required
def edit_profile():
    if current_user.role != 'member':
        return redirect(url_for('login'))

    form = EditProfileForm(obj=current_user.user_obj)

    if form.validate_on_submit():
        current_user.user_obj.name = form.name.data
        current_user.user_obj.age = form.age.data
        current_user.user_obj.gender = form.gender.data
        current_user.user_obj.contact = form.contact.data
        current_user.user_obj.weight = form.weight.data
        current_user.user_obj.height = form.height.data
        db.session.commit()
        flash('Your profile has been updated!', 'success')
        return redirect(url_for('member_dashboard'))

    return render_template('edit_profile.html', form=form)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
