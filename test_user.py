from app import app, db, bcrypt, Admin, Member, Trainer
from datetime import date

with app.app_context():
    db.create_all()

    # Drop existing data
    db.drop_all()
    db.create_all()

    # Create Admin
    hashed_password = bcrypt.generate_password_hash('adminpass').decode('utf-8')
    admin = Admin(name='Admin User', email='admin@test.com', password=hashed_password)
    db.session.add(admin)

    # Create Trainers
    hashed_password = bcrypt.generate_password_hash('trainerpass').decode('utf-8')
    trainer1 = Trainer(name='John Doe', expertise='Weightlifting', email='john.doe@test.com', contact='1234567890', salary=50000, available_time='Mon-Fri 9am-5pm', password=hashed_password)
    trainer2 = Trainer(name='Jane Smith', expertise='Yoga', email='jane.smith@test.com', contact='0987654321', salary=55000, available_time='Mon-Fri 10am-6pm', password=hashed_password)
    db.session.add(trainer1)
    db.session.add(trainer2)

    # Create Members
    hashed_password = bcrypt.generate_password_hash('memberpass').decode('utf-8')
    member1 = Member(name='Alice', age=25, gender='Female', contact='1112223333', email='alice@test.com', password=hashed_password, join_date=date.today())
    member2 = Member(name='Bob', age=30, gender='Male', contact='4445556666', email='bob@test.com', password=hashed_password, join_date=date.today())
    db.session.add(member1)
    db.session.add(member2)

    db.session.commit()

print("Database populated with test users.")
