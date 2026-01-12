from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Divisions(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDivisions(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    division_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadEmployees(BaseModel):
    division_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Remunerations(BaseModel):
    employee_id: Optional[int]=None
    effective_date_dt: Optional[Any]=None
    salary_amount: Optional[float]=None
    pay_frequency: Optional[str]=None
    is_current: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRemunerations(BaseModel):
    employee_id: Optional[int]=None
    effective_date_dt: Optional[Any]=None
    salary_amount: Optional[float]=None
    pay_frequency: Optional[str]=None
    is_current: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class JobOpenings(BaseModel):
    division_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadJobOpenings(BaseModel):
    division_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDivisions(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    division_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    start_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRemunerations(BaseModel):
    employee_id: Optional[int]=None
    effective_date_dt: Optional[str]=None
    salary_amount: Optional[Any]=None
    pay_frequency: Optional[str]=None
    is_current: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: int = Field(...)
    division_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    start_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemunerationsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    effective_date_dt: Optional[str]=None
    salary_amount: Optional[Any]=None
    pay_frequency: Optional[str]=None
    is_current: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobOpenings(BaseModel):
    division_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobOpeningsId(BaseModel):
    id: int = Field(...)
    division_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDivisionsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    location: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetJobOpeningsIdQueryParams(BaseModel):
    """Query parameter validation for get_job_openings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemunerationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_remunerations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDivisionsIdQueryParams(BaseModel):
    """Query parameter validation for get_divisions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJobOpeningsIdQueryParams(BaseModel):
    """Query parameter validation for delete_job_openings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemunerationsIdQueryParams(BaseModel):
    """Query parameter validation for get_remunerations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDivisionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_divisions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
