# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class Student(Base):
    """description: Student model representing a student user in the learning management system."""
    __tablename__ = 'student'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    grade = Column(Integer)

class Instructor(Base):
    """description: Instructor model representing an instructor in the system."""
    __tablename__ = 'instructor'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    department = Column(String)
    email = Column(String)
    phone_number = Column(String)

class Course(Base):
    """description: Course model storing course details offered by instructors."""
    __tablename__ = 'course'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    credit_hours = Column(Integer)
    instructor_id = Column(Integer, ForeignKey('instructor.id'))

class Assignment(Base):
    """description: Assignment model for coursework that needs to be completed by students."""
    __tablename__ = 'assignment'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    due_date = Column(DateTime)
    course_id = Column(Integer, ForeignKey('course.id'))

class Submission(Base):
    """description: Submission model representing student's submission of an assignment."""
    __tablename__ = 'submission'
    id = Column(Integer, primary_key=True)
    assignment_id = Column(Integer, ForeignKey('assignment.id'))
    student_id = Column(Integer, ForeignKey('student.id'))
    submission_date = Column(DateTime)
    grade = Column(Integer)

class Notification(Base):
    """description: Notification model to store details about notifications sent to students."""
    __tablename__ = 'notification'
    id = Column(Integer, primary_key=True)
    message = Column(String)
    sent_at = Column(DateTime)
    recipient_id = Column(Integer, ForeignKey('student.id'))

class Reward(Base):
    """description: Reward model to store rewards given to students."""
    __tablename__ = 'reward'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'))
    description = Column(String)
    date_awarded = Column(DateTime)

class Curriculum(Base):
    """description: Curriculum model mapping courses to instructors."""
    __tablename__ = 'curriculum'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    course_id = Column(Integer, ForeignKey('course.id'))
    instructor_id = Column(Integer, ForeignKey('instructor.id'))

class Attendance(Base):
    """description: Attendance model tracking student attendance."""
    __tablename__ = 'attendance'
    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey('course.id'))
    student_id = Column(Integer, ForeignKey('student.id'))
    date = Column(DateTime)
    status = Column(String)

class Feedback(Base):
    """description: Feedback model for providing feedback on submissions."""
    __tablename__ = 'feedback'
    id = Column(Integer, primary_key=True)
    submission_id = Column(Integer, ForeignKey('submission.id'))
    text = Column(String)

class Reminder(Base):
    """description: Reminder model to alert students about upcoming deadlines."""
    __tablename__ = 'reminder'
    id = Column(Integer, primary_key=True)
    text = Column(String)
    due_date = Column(DateTime)
    student_id = Column(Integer, ForeignKey('student.id'))

class Leaderboard(Base):
    """description: Leaderboard model to manage student rankings."""
    __tablename__ = 'leaderboard'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'))
    points = Column(Integer)
    rank = Column(Integer)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    std1 = Student(name="Alice", email="alice@example.com", grade=10)
    std2 = Student(name="Bob", email="bob@example.com", grade=12)
    std3 = Student(name="Charlie", email="charlie@example.com", grade=11)
    std4 = Student(name="Diana", email="diana@example.com", grade=9)
    ins1 = Instructor(name="Dr. Smith", department="Science", email="smith@example.com", phone_number="1234567890")
    ins2 = Instructor(name="Dr. Jones", department="Mathematics", email="jones@example.com", phone_number="1234567891")
    ins3 = Instructor(name="Prof. Brown", department="Literature", email="brown@example.com", phone_number="1234567892")
    ins4 = Instructor(name="Prof. Adams", department="History", email="adams@example.com", phone_number="1234567893")
    csr1 = Course(title="Biology 101", description="Introduction to Biology.", credit_hours=3, instructor_id=1)
    csr2 = Course(title="Algebra I", description="Fundamental algebraic concepts.", credit_hours=3, instructor_id=2)
    csr3 = Course(title="Analysis of Literature", description="Analyzing literary works.", credit_hours=2, instructor_id=3)
    csr4 = Course(title="World History", description="Comprehensive world history.", credit_hours=4, instructor_id=4)
    asg1 = Assignment(title="Mitosis Lab Report", due_date=date(2023, 10, 20), course_id=1)
    asg2 = Assignment(title="Linear Equations", due_date=date(2023, 11, 5), course_id=2)
    asg3 = Assignment(title="Shakespeare Essay", due_date=date(2023, 12, 10), course_id=3)
    asg4 = Assignment(title="Medieval Era Presentation", due_date=date(2023, 12, 15), course_id=4)
    sub1 = Submission(assignment_id=1, student_id=1, submission_date=date(2023, 10, 18), grade=85)
    sub2 = Submission(assignment_id=2, student_id=2,submission_date=date(2023, 11, 6), grade=90)
    sub3 = Submission(assignment_id=3, student_id=3, submission_date=date(2023, 12, 11), grade=87)
    sub4 = Submission(assignment_id=4, student_id=4, submission_date=date(2023, 12, 14), grade=95)
    nfn1 = Notification(message="Submit your Mitosis Lab Report!", sent_at=date(2023, 10, 19), recipient_id=1)
    nfn2 = Notification(message="Your Algebra quiz is coming up.", sent_at=date(2023, 11, 4), recipient_id=2)
    nfn3 = Notification(message="Submit the Shakespeare essay.", sent_at=date(2023, 12, 9), recipient_id=3)
    nfn4 = Notification(message="Presentation deadline approaching.", sent_at=date(2023, 12, 13), recipient_id=4)
    rw1 = Reward(student_id=1, description="Excellent in Biology Lab.", date_awarded=date(2023, 10, 25))
    rw2 = Reward(student_id=2, description="Perfect in Algebra.", date_awarded=date(2023, 11, 6))
    rw3 = Reward(student_id=3, description="Outstanding Literature Essay.", date_awarded=date(2023, 12, 12))
    rw4 = Reward(student_id=4, description="Top-notch History Presentation.", date_awarded=date(2023, 12, 15))
    crr1 = Curriculum(name="Introductory Biology", course_id=1, instructor_id=1)
    crr2 = Curriculum(name="Basic Algebra", course_id=2, instructor_id=2)
    crr3 = Curriculum(name="Advanced Literature", course_id=3, instructor_id=3)
    crr4 = Curriculum(name="World History Fundamentals", course_id=4, instructor_id=4)
    att1 = Attendance(course_id=1, student_id=1, date=date(2023, 10, 15), status="Present")
    att2 = Attendance(course_id=2, student_id=2, date=date(2023, 11, 1), status="Absent")
    att3 = Attendance(course_id=3, student_id=3, date=date(2023, 11, 30), status="Present")
    att4 = Attendance(course_id=4, student_id=4, date=date(2023, 12, 10), status="Present")
    fdb1 = Feedback(submission_id=1, text="Great work on your biology lab!")
    fdb2 = Feedback(submission_id=2, text="Effort was outstanding in solving equations.")
    fdb3 = Feedback(submission_id=3, text="Your analysis was exceptional.")
    fdb4 = Feedback(submission_id=4, text="Excellent depth on the medieval presentation.")
    rmdr1 = Reminder(text="Don’t forget your next biology class.", due_date=date(2023, 10, 22), student_id=1)
    rmdr2 = Reminder(text="Study checklist before quiz.", due_date=date(2023, 11, 5), student_id=2)
    rmdr3 = Reminder(text="Edit and finalize your essay.", due_date=date(2023, 12, 9), student_id=3)
    rmdr4 = Reminder(text="Prepare for the presentation deadline.", due_date=date(2023, 12, 14), student_id=4)
    lb1 = Leaderboard(student_id=1, points=200, rank=1)
    lb2 = Leaderboard(student_id=2, points=180, rank=2)
    lb3 = Leaderboard(student_id=3, points=150, rank=3)
    lb4 = Leaderboard(student_id=4, points=120, rank=4)
    
    
    
    session.add_all([std1, std2, std3, std4, ins1, ins2, ins3, ins4, csr1, csr2, csr3, csr4, asg1, asg2, asg3, asg4, sub1, sub2, sub3, sub4, nfn1, nfn2, nfn3, nfn4, rw1, rw2, rw3, rw4, crr1, crr2, crr3, crr4, att1, att2, att3, att4, fdb1, fdb2, fdb3, fdb4, rmdr1, rmdr2, rmdr3, rmdr4, lb1, lb2, lb3, lb4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
