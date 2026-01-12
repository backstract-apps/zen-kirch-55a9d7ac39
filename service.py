from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_job_openings_id(db: Session, id: int):

    query = db.query(models.JobOpenings)
    query = query.filter(and_(models.JobOpenings.id == id))

    job_openings_one = query.first()

    job_openings_one = (
        (
            job_openings_one.to_dict()
            if hasattr(job_openings_one, "to_dict")
            else vars(job_openings_one)
        )
        if job_openings_one
        else job_openings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_openings_one": job_openings_one},
    }
    return res


async def post_divisions(db: Session, raw_data: schemas.PostDivisions):
    name: str = raw_data.name
    location: str = raw_data.location
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "location": location,
        "created_at_dt": created_at_dt,
    }
    new_divisions = models.Divisions(**record_to_be_added)
    db.add(new_divisions)
    db.commit()
    # db.refresh(new_divisions)
    divisions_inserted_record = new_divisions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"divisions_inserted_record": divisions_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    division_id: int = raw_data.division_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_title: str = raw_data.job_title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "job_title": job_title,
        "last_name": last_name,
        "first_name": first_name,
        "division_id": division_id,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    # db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def post_remunerations(db: Session, raw_data: schemas.PostRemunerations):
    employee_id: int = raw_data.employee_id
    effective_date_dt: str = convert_to_datetime(raw_data.effective_date_dt)
    salary_amount: float = raw_data.salary_amount
    pay_frequency: str = raw_data.pay_frequency
    is_current: int = raw_data.is_current
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_current": is_current,
        "employee_id": employee_id,
        "created_at_dt": created_at_dt,
        "pay_frequency": pay_frequency,
        "salary_amount": salary_amount,
        "effective_date_dt": effective_date_dt,
    }
    new_remunerations = models.Remunerations(**record_to_be_added)
    db.add(new_remunerations)
    db.commit()
    # db.refresh(new_remunerations)
    remunerations_inserted_record = new_remunerations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remunerations_inserted_record": remunerations_inserted_record},
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    division_id: int = raw_data.division_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_title: str = raw_data.job_title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "job_title": job_title,
            "last_name": last_name,
            "first_name": first_name,
            "division_id": division_id,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()

        # db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_remunerations_id(db: Session, raw_data: schemas.PutRemunerationsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    effective_date_dt: str = convert_to_datetime(raw_data.effective_date_dt)
    salary_amount: float = raw_data.salary_amount
    pay_frequency: str = raw_data.pay_frequency
    is_current: int = raw_data.is_current
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Remunerations)
    query = query.filter(and_(models.Remunerations.id == id))
    remunerations_edited_record = query.first()

    if remunerations_edited_record:
        for key, value in {
            "id": id,
            "is_current": is_current,
            "employee_id": employee_id,
            "created_at_dt": created_at_dt,
            "pay_frequency": pay_frequency,
            "salary_amount": salary_amount,
            "effective_date_dt": effective_date_dt,
        }.items():
            setattr(remunerations_edited_record, key, value)

        db.commit()

        # db.refresh(remunerations_edited_record)

        remunerations_edited_record = (
            remunerations_edited_record.to_dict()
            if hasattr(remunerations_edited_record, "to_dict")
            else vars(remunerations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remunerations_edited_record": remunerations_edited_record},
    }
    return res


async def delete_remunerations_id(db: Session, id: int):

    query = db.query(models.Remunerations)
    query = query.filter(and_(models.Remunerations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        remunerations_deleted = record_to_delete.to_dict()
    else:
        remunerations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remunerations_deleted": remunerations_deleted},
    }
    return res


async def get_remunerations(db: Session):

    query = db.query(models.Remunerations)

    remunerations_all = query.all()
    remunerations_all = (
        [new_data.to_dict() for new_data in remunerations_all]
        if remunerations_all
        else remunerations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remunerations_all": remunerations_all},
    }
    return res


async def get_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def post_job_openings(db: Session, raw_data: schemas.PostJobOpenings):
    division_id: int = raw_data.division_id
    title: str = raw_data.title
    description: str = raw_data.description
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "description": description,
        "division_id": division_id,
        "created_at_dt": created_at_dt,
    }
    new_job_openings = models.JobOpenings(**record_to_be_added)
    db.add(new_job_openings)
    db.commit()
    # db.refresh(new_job_openings)
    job_openings_inserted_record = new_job_openings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_openings_inserted_record": job_openings_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_divisions(db: Session):

    query = db.query(models.Divisions)

    divisions_all = query.all()
    divisions_all = (
        [new_data.to_dict() for new_data in divisions_all]
        if divisions_all
        else divisions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"divisions_all": divisions_all},
    }
    return res


async def get_divisions_id(db: Session, id: int):

    query = db.query(models.Divisions)
    query = query.filter(and_(models.Divisions.id == id))

    divisions_one = query.first()

    divisions_one = (
        (
            divisions_one.to_dict()
            if hasattr(divisions_one, "to_dict")
            else vars(divisions_one)
        )
        if divisions_one
        else divisions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"divisions_one": divisions_one},
    }
    return res


async def put_job_openings_id(db: Session, raw_data: schemas.PutJobOpeningsId):
    id: int = raw_data.id
    division_id: int = raw_data.division_id
    title: str = raw_data.title
    description: str = raw_data.description
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.JobOpenings)
    query = query.filter(and_(models.JobOpenings.id == id))
    job_openings_edited_record = query.first()

    if job_openings_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "description": description,
            "division_id": division_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(job_openings_edited_record, key, value)

        db.commit()

        # db.refresh(job_openings_edited_record)

        job_openings_edited_record = (
            job_openings_edited_record.to_dict()
            if hasattr(job_openings_edited_record, "to_dict")
            else vars(job_openings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_openings_edited_record": job_openings_edited_record},
    }
    return res


async def delete_job_openings_id(db: Session, id: int):

    query = db.query(models.JobOpenings)
    query = query.filter(and_(models.JobOpenings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        job_openings_deleted = record_to_delete.to_dict()
    else:
        job_openings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_openings_deleted": job_openings_deleted},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_remunerations_id(db: Session, id: int):

    query = db.query(models.Remunerations)
    query = query.filter(and_(models.Remunerations.id == id))

    remunerations_one = query.first()

    remunerations_one = (
        (
            remunerations_one.to_dict()
            if hasattr(remunerations_one, "to_dict")
            else vars(remunerations_one)
        )
        if remunerations_one
        else remunerations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remunerations_one": remunerations_one},
    }
    return res


async def put_divisions_id(db: Session, raw_data: schemas.PutDivisionsId):
    id: int = raw_data.id
    name: str = raw_data.name
    location: str = raw_data.location
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Divisions)
    query = query.filter(and_(models.Divisions.id == id))
    divisions_edited_record = query.first()

    if divisions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "location": location,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(divisions_edited_record, key, value)

        db.commit()

        # db.refresh(divisions_edited_record)

        divisions_edited_record = (
            divisions_edited_record.to_dict()
            if hasattr(divisions_edited_record, "to_dict")
            else vars(divisions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"divisions_edited_record": divisions_edited_record},
    }
    return res


async def delete_divisions_id(db: Session, id: int):

    query = db.query(models.Divisions)
    query = query.filter(and_(models.Divisions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        divisions_deleted = record_to_delete.to_dict()
    else:
        divisions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"divisions_deleted": divisions_deleted},
    }
    return res


async def get_job_openings(db: Session):

    query = db.query(models.JobOpenings)

    job_openings_all = query.all()
    job_openings_all = (
        [new_data.to_dict() for new_data in job_openings_all]
        if job_openings_all
        else job_openings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_openings_all": job_openings_all},
    }
    return res


async def delete_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res
