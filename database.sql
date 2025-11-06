-- Admin Table
CREATE TABLE admin (
    admin_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

-- Member Table
CREATE TABLE member (
    member_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    age INT,
    gender VARCHAR(10),
    contact VARCHAR(20),
    weight DECIMAL(5,2),
    height DECIMAL(5,2),
    bmi DECIMAL(4,2),
    join_date DATE,
    plan_id INT,
    trainer_id INT,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    FOREIGN KEY (plan_id) REFERENCES membership_plan(plan_id),
    FOREIGN KEY (trainer_id) REFERENCES trainer(trainer_id)
);

-- Trainer Table
CREATE TABLE trainer (
    trainer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    expertise VARCHAR(255),
    email VARCHAR(255) UNIQUE NOT NULL,
    contact VARCHAR(20),
    salary DECIMAL(10,2),
    available_time VARCHAR(255),
    password VARCHAR(255) NOT NULL
);

-- Membership Plan Table
CREATE TABLE membership_plan (
    plan_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    duration_months INT NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

-- Payment Table
CREATE TABLE payment (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT,
    amount DECIMAL(10,2) NOT NULL,
    date DATE,
    status VARCHAR(20) DEFAULT 'pending',
    method VARCHAR(50),
    FOREIGN KEY (member_id) REFERENCES member(member_id)
);

-- Attendance Table
CREATE TABLE attendance (
    att_id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT,
    checkin_time DATETIME,
    checkout_time DATETIME,
    date DATE,
    FOREIGN KEY (member_id) REFERENCES member(member_id)
);

-- Workout Plan Table
CREATE TABLE workout_plan (
    plan_id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT,
    exercise VARCHAR(255),
    sets INT,
    reps INT,
    rest_time VARCHAR(50),
    FOREIGN KEY (member_id) REFERENCES member(member_id)
);

-- Diet Plan Table
CREATE TABLE diet_plan (
    plan_id INT PRIMARY KEY AUTO_INCREMENT,
    member_id INT,
    meal_time VARCHAR(50),
    food VARCHAR(255),
    calories INT,
    FOREIGN KEY (member_id) REFERENCES member(member_id)
);

-- Notifications Table
CREATE TABLE notifications (
    notif_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    role VARCHAR(20),
    message VARCHAR(255),
    date DATETIME,
    type VARCHAR(50)
);
