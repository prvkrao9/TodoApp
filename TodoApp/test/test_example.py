from psycopg2._psycopg import Boolean
import pytest


def test_equal_or_not_equal():
    assert True == True

def test_is_instance():
    assert isinstance("This is a string", str)
    assert not isinstance("This is a string", int)

def test_type():
    assert type(True) is bool
    assert not type(False) is int

class Student:
    def __init__(self, first_name:str, last_name:str,major:str,years:int):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years

@pytest.fixture
def default_student():
    return Student("John", "Doe","Computer Science",1)

def test_default_student(default_student):
    assert default_student.first_name == "John"
    assert default_student.last_name == "Doe"
    assert default_student.major == "Computer Science"
    assert default_student.years == 1
