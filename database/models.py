# coding: utf-8
from sqlalchemy import DECIMAL, DateTime  # API Logic Server GenAI assist
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

########################################################################################################################
# Classes describing database for SqlAlchemy ORM, initially created by schema introspection.
#
# Alter this file per your database maintenance policy
#    See https://apilogicserver.github.io/Docs/Project-Rebuild/#rebuilding
#
# Created:  September 19, 2025 19:51:41
# Database: sqlite:////tmp/tmp.2jVBLCrGqY-01K5HRAZMNJVYBFVYATT82C5EC/LearningManagementSystem/database/db.sqlite
# Dialect:  sqlite
#
# mypy: ignore-errors
########################################################################################################################
 
from database.system.SAFRSBaseX import SAFRSBaseX, TestBase
from flask_login import UserMixin
import safrs, flask_sqlalchemy, os
from safrs import jsonapi_attr
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.sql.sqltypes import NullType
from typing import List

db = SQLAlchemy() 
Base = declarative_base()  # type: flask_sqlalchemy.model.DefaultMeta
metadata = Base.metadata

#NullType = db.String  # datatype fixup
#TIMESTAMP= db.TIMESTAMP

from sqlalchemy.dialects.sqlite import *

if os.getenv('APILOGICPROJECT_NO_FLASK') is None or os.getenv('APILOGICPROJECT_NO_FLASK') == 'None':
    Base = SAFRSBaseX   # enables rules to be used outside of Flask, e.g., test data loading
else:
    Base = TestBase     # ensure proper types, so rules work for data loading
    print('*** Models.py Using TestBase ***')



class Instructor(Base):  # type: ignore
    """
    description: Instructor model representing an instructor in the system.
    """
    __tablename__ = 'instructor'
    _s_collection_name = 'Instructor'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)
    department = Column(String)
    email = Column(String)
    phone_number = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    CourseList : Mapped[List["Course"]] = relationship(back_populates="instructor")
    CurriculumList : Mapped[List["Curriculum"]] = relationship(back_populates="instructor")



class Student(Base):  # type: ignore
    """
    description: Student model representing a student user in the learning management system.
    """
    __tablename__ = 'student'
    _s_collection_name = 'Student'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    grade = Column(Integer)

    # parent relationships (access parent)

    # child relationships (access children)
    LeaderboardList : Mapped[List["Leaderboard"]] = relationship(back_populates="student")
    NotificationList : Mapped[List["Notification"]] = relationship(back_populates="recipient")
    ReminderList : Mapped[List["Reminder"]] = relationship(back_populates="student")
    RewardList : Mapped[List["Reward"]] = relationship(back_populates="student")
    AttendanceList : Mapped[List["Attendance"]] = relationship(back_populates="student")
    SubmissionList : Mapped[List["Submission"]] = relationship(back_populates="student")



class Course(Base):  # type: ignore
    """
    description: Course model storing course details offered by instructors.
    """
    __tablename__ = 'course'
    _s_collection_name = 'Course'  # type: ignore

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    credit_hours = Column(Integer)
    instructor_id = Column(ForeignKey('instructor.id'))

    # parent relationships (access parent)
    instructor : Mapped["Instructor"] = relationship(back_populates=("CourseList"))

    # child relationships (access children)
    AssignmentList : Mapped[List["Assignment"]] = relationship(back_populates="course")
    AttendanceList : Mapped[List["Attendance"]] = relationship(back_populates="course")
    CurriculumList : Mapped[List["Curriculum"]] = relationship(back_populates="course")



class Leaderboard(Base):  # type: ignore
    """
    description: Leaderboard model to manage student rankings.
    """
    __tablename__ = 'leaderboard'
    _s_collection_name = 'Leaderboard'  # type: ignore

    id = Column(Integer, primary_key=True)
    student_id = Column(ForeignKey('student.id'))
    points = Column(Integer)
    rank = Column(Integer)

    # parent relationships (access parent)
    student : Mapped["Student"] = relationship(back_populates=("LeaderboardList"))

    # child relationships (access children)



class Notification(Base):  # type: ignore
    """
    description: Notification model to store details about notifications sent to students.
    """
    __tablename__ = 'notification'
    _s_collection_name = 'Notification'  # type: ignore

    id = Column(Integer, primary_key=True)
    message = Column(String)
    sent_at = Column(DateTime)
    recipient_id = Column(ForeignKey('student.id'))

    # parent relationships (access parent)
    recipient : Mapped["Student"] = relationship(back_populates=("NotificationList"))

    # child relationships (access children)



class Reminder(Base):  # type: ignore
    """
    description: Reminder model to alert students about upcoming deadlines.
    """
    __tablename__ = 'reminder'
    _s_collection_name = 'Reminder'  # type: ignore

    id = Column(Integer, primary_key=True)
    text = Column(String)
    due_date = Column(DateTime)
    student_id = Column(ForeignKey('student.id'))

    # parent relationships (access parent)
    student : Mapped["Student"] = relationship(back_populates=("ReminderList"))

    # child relationships (access children)



class Reward(Base):  # type: ignore
    """
    description: Reward model to store rewards given to students.
    """
    __tablename__ = 'reward'
    _s_collection_name = 'Reward'  # type: ignore

    id = Column(Integer, primary_key=True)
    student_id = Column(ForeignKey('student.id'))
    description = Column(String)
    date_awarded = Column(DateTime)

    # parent relationships (access parent)
    student : Mapped["Student"] = relationship(back_populates=("RewardList"))

    # child relationships (access children)



class Assignment(Base):  # type: ignore
    """
    description: Assignment model for coursework that needs to be completed by students.
    """
    __tablename__ = 'assignment'
    _s_collection_name = 'Assignment'  # type: ignore

    id = Column(Integer, primary_key=True)
    title = Column(String)
    due_date = Column(DateTime)
    course_id = Column(ForeignKey('course.id'))

    # parent relationships (access parent)
    course : Mapped["Course"] = relationship(back_populates=("AssignmentList"))

    # child relationships (access children)
    SubmissionList : Mapped[List["Submission"]] = relationship(back_populates="assignment")



class Attendance(Base):  # type: ignore
    """
    description: Attendance model tracking student attendance.
    """
    __tablename__ = 'attendance'
    _s_collection_name = 'Attendance'  # type: ignore

    id = Column(Integer, primary_key=True)
    course_id = Column(ForeignKey('course.id'))
    student_id = Column(ForeignKey('student.id'))
    date = Column(DateTime)
    status = Column(String)

    # parent relationships (access parent)
    course : Mapped["Course"] = relationship(back_populates=("AttendanceList"))
    student : Mapped["Student"] = relationship(back_populates=("AttendanceList"))

    # child relationships (access children)



class Curriculum(Base):  # type: ignore
    """
    description: Curriculum model mapping courses to instructors.
    """
    __tablename__ = 'curriculum'
    _s_collection_name = 'Curriculum'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)
    course_id = Column(ForeignKey('course.id'))
    instructor_id = Column(ForeignKey('instructor.id'))

    # parent relationships (access parent)
    course : Mapped["Course"] = relationship(back_populates=("CurriculumList"))
    instructor : Mapped["Instructor"] = relationship(back_populates=("CurriculumList"))

    # child relationships (access children)



class Submission(Base):  # type: ignore
    """
    description: Submission model representing student's submission of an assignment.
    """
    __tablename__ = 'submission'
    _s_collection_name = 'Submission'  # type: ignore

    id = Column(Integer, primary_key=True)
    assignment_id = Column(ForeignKey('assignment.id'))
    student_id = Column(ForeignKey('student.id'))
    submission_date = Column(DateTime)
    grade = Column(Integer)

    # parent relationships (access parent)
    assignment : Mapped["Assignment"] = relationship(back_populates=("SubmissionList"))
    student : Mapped["Student"] = relationship(back_populates=("SubmissionList"))

    # child relationships (access children)
    FeedbackList : Mapped[List["Feedback"]] = relationship(back_populates="submission")



class Feedback(Base):  # type: ignore
    """
    description: Feedback model for providing feedback on submissions.
    """
    __tablename__ = 'feedback'
    _s_collection_name = 'Feedback'  # type: ignore

    id = Column(Integer, primary_key=True)
    submission_id = Column(ForeignKey('submission.id'))
    text = Column(String)

    # parent relationships (access parent)
    submission : Mapped["Submission"] = relationship(back_populates=("FeedbackList"))

    # child relationships (access children)
