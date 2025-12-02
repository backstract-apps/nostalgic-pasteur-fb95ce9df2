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
        return None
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


async def get_performance_reviews(db: Session):

    query = db.query(models.PerformanceReviews)

    performance_reviews_all = query.all()
    performance_reviews_all = (
        [new_data.to_dict() for new_data in performance_reviews_all]
        if performance_reviews_all
        else performance_reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_all": performance_reviews_all},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    department_id: int = raw_data.department_id
    manager_id: int = raw_data.manager_id
    employee_number: str = raw_data.employee_number
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    user_role: str = raw_data.user_role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "user_role": user_role,
        "created_at": created_at,
        "first_name": first_name,
        "manager_id": manager_id,
        "department_id": department_id,
        "employee_number": employee_number,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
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


async def get_policies(db: Session):

    query = db.query(models.Policies)

    policies_all = query.all()
    policies_all = (
        [new_data.to_dict() for new_data in policies_all]
        if policies_all
        else policies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policies_all": policies_all},
    }
    return res


async def get_policies_id(db: Session, id: int):

    query = db.query(models.Policies)
    query = query.filter(and_(models.Policies.id == id))

    policies_one = query.first()

    policies_one = (
        (
            policies_one.to_dict()
            if hasattr(policies_one, "to_dict")
            else vars(policies_one)
        )
        if policies_one
        else policies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policies_one": policies_one},
    }
    return res


async def put_policies_id(db: Session, raw_data: schemas.PutPoliciesId):
    id: int = raw_data.id
    title: str = raw_data.title
    category: str = raw_data.category
    version_number: str = raw_data.version_number
    content: str = raw_data.content
    requires_acknowledgement: int = raw_data.requires_acknowledgement
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Policies)
    query = query.filter(and_(models.Policies.id == id))
    policies_edited_record = query.first()

    if policies_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "content": content,
            "category": category,
            "created_at": created_at,
            "version_number": version_number,
            "requires_acknowledgement": requires_acknowledgement,
        }.items():
            setattr(policies_edited_record, key, value)

        db.commit()
        db.refresh(policies_edited_record)

        policies_edited_record = (
            policies_edited_record.to_dict()
            if hasattr(policies_edited_record, "to_dict")
            else vars(policies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policies_edited_record": policies_edited_record},
    }
    return res


async def delete_policies_id(db: Session, id: int):

    query = db.query(models.Policies)
    query = query.filter(and_(models.Policies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        policies_deleted = record_to_delete.to_dict()
    else:
        policies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policies_deleted": policies_deleted},
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    department_id: int = raw_data.department_id
    manager_id: int = raw_data.manager_id
    employee_number: str = raw_data.employee_number
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    user_role: str = raw_data.user_role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "user_role": user_role,
            "created_at": created_at,
            "first_name": first_name,
            "manager_id": manager_id,
            "department_id": department_id,
            "employee_number": employee_number,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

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


async def post_performance_reviews(
    db: Session, raw_data: schemas.PostPerformanceReviews
):
    employee_id: int = raw_data.employee_id
    reviewer_id: int = raw_data.reviewer_id
    review_period: str = raw_data.review_period
    overall_rating: float = raw_data.overall_rating
    status: str = raw_data.status
    finalized_at: str = convert_to_datetime(raw_data.finalized_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "employee_id": employee_id,
        "reviewer_id": reviewer_id,
        "finalized_at": finalized_at,
        "review_period": review_period,
        "overall_rating": overall_rating,
    }
    new_performance_reviews = models.PerformanceReviews(**record_to_be_added)
    db.add(new_performance_reviews)
    db.commit()
    db.refresh(new_performance_reviews)
    performance_reviews_inserted_record = new_performance_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_reviews_inserted_record": performance_reviews_inserted_record
        },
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


async def get_departments(db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_all": departments_all},
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "created_at": created_at}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res


async def get_pay_stubs(db: Session):

    query = db.query(models.PayStubs)

    pay_stubs_all = query.all()
    pay_stubs_all = (
        [new_data.to_dict() for new_data in pay_stubs_all]
        if pay_stubs_all
        else pay_stubs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pay_stubs_all": pay_stubs_all},
    }
    return res


async def post_pay_stubs(db: Session, raw_data: schemas.PostPayStubs):
    employee_id: int = raw_data.employee_id
    pay_date: datetime.date = convert_to_datetime(raw_data.pay_date)
    gross_pay: float = raw_data.gross_pay
    net_pay: float = raw_data.net_pay
    document_url: str = raw_data.document_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "net_pay": net_pay,
        "pay_date": pay_date,
        "gross_pay": gross_pay,
        "created_at": created_at,
        "employee_id": employee_id,
        "document_url": document_url,
    }
    new_pay_stubs = models.PayStubs(**record_to_be_added)
    db.add(new_pay_stubs)
    db.commit()
    db.refresh(new_pay_stubs)
    pay_stubs_inserted_record = new_pay_stubs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pay_stubs_inserted_record": pay_stubs_inserted_record},
    }
    return res


async def put_pay_stubs_id(db: Session, raw_data: schemas.PutPayStubsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    pay_date: datetime.date = convert_to_datetime(raw_data.pay_date)
    gross_pay: float = raw_data.gross_pay
    net_pay: float = raw_data.net_pay
    document_url: str = raw_data.document_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PayStubs)
    query = query.filter(and_(models.PayStubs.id == id))
    pay_stubs_edited_record = query.first()

    if pay_stubs_edited_record:
        for key, value in {
            "id": id,
            "net_pay": net_pay,
            "pay_date": pay_date,
            "gross_pay": gross_pay,
            "created_at": created_at,
            "employee_id": employee_id,
            "document_url": document_url,
        }.items():
            setattr(pay_stubs_edited_record, key, value)

        db.commit()
        db.refresh(pay_stubs_edited_record)

        pay_stubs_edited_record = (
            pay_stubs_edited_record.to_dict()
            if hasattr(pay_stubs_edited_record, "to_dict")
            else vars(pay_stubs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pay_stubs_edited_record": pay_stubs_edited_record},
    }
    return res


async def delete_pay_stubs_id(db: Session, id: int):

    query = db.query(models.PayStubs)
    query = query.filter(and_(models.PayStubs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pay_stubs_deleted = record_to_delete.to_dict()
    else:
        pay_stubs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pay_stubs_deleted": pay_stubs_deleted},
    }
    return res


async def get_time_off_requests(db: Session):

    query = db.query(models.TimeOffRequests)

    time_off_requests_all = query.all()
    time_off_requests_all = (
        [new_data.to_dict() for new_data in time_off_requests_all]
        if time_off_requests_all
        else time_off_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_off_requests_all": time_off_requests_all},
    }
    return res


async def delete_performance_reviews_id(db: Session, id: int):

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        performance_reviews_deleted = record_to_delete.to_dict()
    else:
        performance_reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_deleted": performance_reviews_deleted},
    }
    return res


async def get_policy_acknowledgements(db: Session):

    query = db.query(models.PolicyAcknowledgements)

    policy_acknowledgements_all = query.all()
    policy_acknowledgements_all = (
        [new_data.to_dict() for new_data in policy_acknowledgements_all]
        if policy_acknowledgements_all
        else policy_acknowledgements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policy_acknowledgements_all": policy_acknowledgements_all},
    }
    return res


async def post_policies(db: Session, raw_data: schemas.PostPolicies):
    title: str = raw_data.title
    category: str = raw_data.category
    version_number: str = raw_data.version_number
    content: str = raw_data.content
    requires_acknowledgement: int = raw_data.requires_acknowledgement
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "content": content,
        "category": category,
        "created_at": created_at,
        "version_number": version_number,
        "requires_acknowledgement": requires_acknowledgement,
    }
    new_policies = models.Policies(**record_to_be_added)
    db.add(new_policies)
    db.commit()
    db.refresh(new_policies)
    policies_inserted_record = new_policies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policies_inserted_record": policies_inserted_record},
    }
    return res


async def put_time_off_requests_id(db: Session, raw_data: schemas.PutTimeOffRequestsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    approver_id: int = raw_data.approver_id
    request_type: str = raw_data.request_type
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    duration_days: float = raw_data.duration_days
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TimeOffRequests)
    query = query.filter(and_(models.TimeOffRequests.id == id))
    time_off_requests_edited_record = query.first()

    if time_off_requests_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "start_date": start_date,
            "approver_id": approver_id,
            "employee_id": employee_id,
            "request_type": request_type,
            "duration_days": duration_days,
        }.items():
            setattr(time_off_requests_edited_record, key, value)

        db.commit()
        db.refresh(time_off_requests_edited_record)

        time_off_requests_edited_record = (
            time_off_requests_edited_record.to_dict()
            if hasattr(time_off_requests_edited_record, "to_dict")
            else vars(time_off_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_off_requests_edited_record": time_off_requests_edited_record},
    }
    return res


async def delete_time_off_requests_id(db: Session, id: int):

    query = db.query(models.TimeOffRequests)
    query = query.filter(and_(models.TimeOffRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        time_off_requests_deleted = record_to_delete.to_dict()
    else:
        time_off_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_off_requests_deleted": time_off_requests_deleted},
    }
    return res


async def post_policy_acknowledgements(
    db: Session, raw_data: schemas.PostPolicyAcknowledgements
):
    employee_id: int = raw_data.employee_id
    policy_id: int = raw_data.policy_id
    acknowledged_at: str = convert_to_datetime(raw_data.acknowledged_at)

    record_to_be_added = {
        "policy_id": policy_id,
        "employee_id": employee_id,
        "acknowledged_at": acknowledged_at,
    }
    new_policy_acknowledgements = models.PolicyAcknowledgements(**record_to_be_added)
    db.add(new_policy_acknowledgements)
    db.commit()
    db.refresh(new_policy_acknowledgements)
    policy_acknowledgements_inserted_record = new_policy_acknowledgements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "policy_acknowledgements_inserted_record": policy_acknowledgements_inserted_record
        },
    }
    return res


async def delete_policy_acknowledgements_employee_id(db: Session, employee_id: int):

    query = db.query(models.PolicyAcknowledgements)
    query = query.filter(and_(models.PolicyAcknowledgements.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        policy_acknowledgements_deleted = record_to_delete.to_dict()
    else:
        policy_acknowledgements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policy_acknowledgements_deleted": policy_acknowledgements_deleted},
    }
    return res


async def get_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_one": departments_one},
    }
    return res


async def put_departments_id(db: Session, raw_data: schemas.PutDepartmentsId):
    id: int = raw_data.id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {"id": id, "name": name, "created_at": created_at}.items():
            setattr(departments_edited_record, key, value)

        db.commit()
        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_edited_record": departments_edited_record},
    }
    return res


async def get_pay_stubs_id(db: Session, id: int):

    query = db.query(models.PayStubs)
    query = query.filter(and_(models.PayStubs.id == id))

    pay_stubs_one = query.first()

    pay_stubs_one = (
        (
            pay_stubs_one.to_dict()
            if hasattr(pay_stubs_one, "to_dict")
            else vars(pay_stubs_one)
        )
        if pay_stubs_one
        else pay_stubs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pay_stubs_one": pay_stubs_one},
    }
    return res


async def put_performance_reviews_id(
    db: Session, raw_data: schemas.PutPerformanceReviewsId
):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    reviewer_id: int = raw_data.reviewer_id
    review_period: str = raw_data.review_period
    overall_rating: float = raw_data.overall_rating
    status: str = raw_data.status
    finalized_at: str = convert_to_datetime(raw_data.finalized_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.id == id))
    performance_reviews_edited_record = query.first()

    if performance_reviews_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "employee_id": employee_id,
            "reviewer_id": reviewer_id,
            "finalized_at": finalized_at,
            "review_period": review_period,
            "overall_rating": overall_rating,
        }.items():
            setattr(performance_reviews_edited_record, key, value)

        db.commit()
        db.refresh(performance_reviews_edited_record)

        performance_reviews_edited_record = (
            performance_reviews_edited_record.to_dict()
            if hasattr(performance_reviews_edited_record, "to_dict")
            else vars(performance_reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_reviews_edited_record": performance_reviews_edited_record
        },
    }
    return res


async def get_time_off_requests_id(db: Session, id: int):

    query = db.query(models.TimeOffRequests)
    query = query.filter(and_(models.TimeOffRequests.id == id))

    time_off_requests_one = query.first()

    time_off_requests_one = (
        (
            time_off_requests_one.to_dict()
            if hasattr(time_off_requests_one, "to_dict")
            else vars(time_off_requests_one)
        )
        if time_off_requests_one
        else time_off_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"time_off_requests_one": time_off_requests_one},
    }
    return res


async def post_time_off_requests(db: Session, raw_data: schemas.PostTimeOffRequests):
    employee_id: int = raw_data.employee_id
    approver_id: int = raw_data.approver_id
    request_type: str = raw_data.request_type
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    duration_days: float = raw_data.duration_days
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "start_date": start_date,
        "approver_id": approver_id,
        "employee_id": employee_id,
        "request_type": request_type,
        "duration_days": duration_days,
    }
    new_time_off_requests = models.TimeOffRequests(**record_to_be_added)
    db.add(new_time_off_requests)
    db.commit()
    db.refresh(new_time_off_requests)
    time_off_requests_inserted_record = new_time_off_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "time_off_requests_inserted_record": time_off_requests_inserted_record
        },
    }
    return res


async def get_policy_acknowledgements_employee_id(db: Session, employee_id: int):

    query = db.query(models.PolicyAcknowledgements)
    query = query.filter(and_(models.PolicyAcknowledgements.employee_id == employee_id))

    policy_acknowledgements_one = query.first()

    policy_acknowledgements_one = (
        (
            policy_acknowledgements_one.to_dict()
            if hasattr(policy_acknowledgements_one, "to_dict")
            else vars(policy_acknowledgements_one)
        )
        if policy_acknowledgements_one
        else policy_acknowledgements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"policy_acknowledgements_one": policy_acknowledgements_one},
    }
    return res


async def get_performance_reviews_id(db: Session, id: int):

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.id == id))

    performance_reviews_one = query.first()

    performance_reviews_one = (
        (
            performance_reviews_one.to_dict()
            if hasattr(performance_reviews_one, "to_dict")
            else vars(performance_reviews_one)
        )
        if performance_reviews_one
        else performance_reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_one": performance_reviews_one},
    }
    return res


async def delete_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_deleted": departments_deleted},
    }
    return res


async def put_policy_acknowledgements_employee_id(
    db: Session, raw_data: schemas.PutPolicyAcknowledgementsEmployeeId
):
    employee_id: int = raw_data.employee_id
    policy_id: int = raw_data.policy_id
    acknowledged_at: str = convert_to_datetime(raw_data.acknowledged_at)

    query = db.query(models.PolicyAcknowledgements)
    query = query.filter(and_(models.PolicyAcknowledgements.employee_id == employee_id))
    policy_acknowledgements_edited_record = query.first()

    if policy_acknowledgements_edited_record:
        for key, value in {
            "policy_id": policy_id,
            "employee_id": employee_id,
            "acknowledged_at": acknowledged_at,
        }.items():
            setattr(policy_acknowledgements_edited_record, key, value)

        db.commit()
        db.refresh(policy_acknowledgements_edited_record)

        policy_acknowledgements_edited_record = (
            policy_acknowledgements_edited_record.to_dict()
            if hasattr(policy_acknowledgements_edited_record, "to_dict")
            else vars(policy_acknowledgements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "policy_acknowledgements_edited_record": policy_acknowledgements_edited_record
        },
    }
    return res
