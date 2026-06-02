CREATE TABLE teachers(
    teacher_id INT PRIMARY KEY AUTO_INCREMENT,
    teacher_name VARCHAR(100)
);

CREATE TABLE subjects(
    subject_id VARCHAR(20) PRIMARY KEY,
    subject_name VARCHAR(100),
    teacher_id INT,
    periods_per_week INT
);

CREATE TABLE classes(
    class_id INT PRIMARY KEY AUTO_INCREMENT,
    class_name VARCHAR(50)
);

CREATE TABLE timetable(
    timetable_id INT PRIMARY KEY AUTO_INCREMENT,
    class_id INT,
    day_name VARCHAR(20),
    period_number INT,
    subject_id VARCHAR(20)
);