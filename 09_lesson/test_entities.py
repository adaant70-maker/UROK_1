import pytest
from models import Student

def test_add_student(session):
    student = Student(name="Ivan Ivanov", group="MATH-101")
    session.add(student)
    session.commit()

    # Проверка, что запись реально появилась
    result = session.query(Student).filter_by(name="Ivan Ivanov").first()
    assert result is not None
    assert result.group == "MATH-101"

def test_update_student(session):
    # Сначала добавим
    student = Student(name="Petr Petrov", group="PHYS-202")
    session.add(student)
    session.commit()

    # Обновим
    student.group = "PHYS-303"
    session.commit()

    updated = session.query(Student).filter_by(name="Petr Petrov").first()
    assert updated is not None
    assert updated.group == "PHYS-303"

def test_delete_student(session):
    # Добавим
    student = Student(name="Anna Sidorova", group="CHEM-105")
    session.add(student)
    session.commit()

    # Удалим
    session.delete(student)
    session.commit()

    # Проверим, что записи нет
    deleted = session.query(Student).filter_by(name="Anna Sidorova").first()
    assert deleted is None
