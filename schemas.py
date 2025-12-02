from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Departments(BaseModel):
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadDepartments(BaseModel):
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    department_id: Optional[int]=None
    manager_id: Optional[int]=None
    employee_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    user_role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadEmployees(BaseModel):
    department_id: Optional[int]=None
    manager_id: Optional[int]=None
    employee_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    user_role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TimeOffRequests(BaseModel):
    employee_id: Optional[int]=None
    approver_id: Optional[int]=None
    request_type: Optional[str]=None
    start_date: Optional[datetime.date]=None
    duration_days: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTimeOffRequests(BaseModel):
    employee_id: Optional[int]=None
    approver_id: Optional[int]=None
    request_type: Optional[str]=None
    start_date: Optional[datetime.date]=None
    duration_days: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PayStubs(BaseModel):
    employee_id: Optional[int]=None
    pay_date: Optional[datetime.date]=None
    gross_pay: Optional[float]=None
    net_pay: Optional[float]=None
    document_url: Optional[str]=None
    created_at: Optional[Any]=None


class ReadPayStubs(BaseModel):
    employee_id: Optional[int]=None
    pay_date: Optional[datetime.date]=None
    gross_pay: Optional[float]=None
    net_pay: Optional[float]=None
    document_url: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Policies(BaseModel):
    title: Optional[str]=None
    category: Optional[str]=None
    version_number: Optional[str]=None
    content: Optional[str]=None
    requires_acknowledgement: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPolicies(BaseModel):
    title: Optional[str]=None
    category: Optional[str]=None
    version_number: Optional[str]=None
    content: Optional[str]=None
    requires_acknowledgement: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PolicyAcknowledgements(BaseModel):
    employee_id: int
    policy_id: int
    acknowledged_at: Optional[Any]=None


class ReadPolicyAcknowledgements(BaseModel):
    employee_id: int
    policy_id: int
    acknowledged_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PerformanceReviews(BaseModel):
    employee_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    review_period: Optional[str]=None
    overall_rating: Optional[float]=None
    status: Optional[str]=None
    finalized_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadPerformanceReviews(BaseModel):
    employee_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    review_period: Optional[str]=None
    overall_rating: Optional[float]=None
    status: Optional[str]=None
    finalized_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostEmployees(BaseModel):
    department_id: Optional[int]=None
    manager_id: Optional[int]=None
    employee_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    user_role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPoliciesId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    category: Optional[str]=None
    version_number: Optional[str]=None
    content: Optional[str]=None
    requires_acknowledgement: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: int = Field(...)
    department_id: Optional[int]=None
    manager_id: Optional[int]=None
    employee_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    user_role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPerformanceReviews(BaseModel):
    employee_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    review_period: Optional[str]=None
    overall_rating: Optional[Any]=None
    status: Optional[str]=None
    finalized_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayStubs(BaseModel):
    employee_id: Optional[int]=None
    pay_date: Optional[Any]=None
    gross_pay: Optional[Any]=None
    net_pay: Optional[Any]=None
    document_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPayStubsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    pay_date: Optional[Any]=None
    gross_pay: Optional[Any]=None
    net_pay: Optional[Any]=None
    document_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPolicies(BaseModel):
    title: Optional[str]=None
    category: Optional[str]=None
    version_number: Optional[str]=None
    content: Optional[str]=None
    requires_acknowledgement: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTimeOffRequestsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    approver_id: Optional[int]=None
    request_type: Optional[str]=None
    start_date: Optional[Any]=None
    duration_days: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPolicyAcknowledgements(BaseModel):
    employee_id: int = Field(...)
    policy_id: int = Field(...)
    acknowledged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDepartmentsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPerformanceReviewsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    review_period: Optional[str]=None
    overall_rating: Optional[Any]=None
    status: Optional[str]=None
    finalized_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTimeOffRequests(BaseModel):
    employee_id: Optional[int]=None
    approver_id: Optional[int]=None
    request_type: Optional[str]=None
    start_date: Optional[Any]=None
    duration_days: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPolicyAcknowledgementsEmployeeId(BaseModel):
    employee_id: int = Field(...)
    policy_id: int = Field(...)
    acknowledged_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPoliciesIdQueryParams(BaseModel):
    """Query parameter validation for get_policies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePoliciesIdQueryParams(BaseModel):
    """Query parameter validation for delete_policies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePayStubsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pay_stubs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePerformanceReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_performance_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTimeOffRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_time_off_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePolicyAcknowledgementsEmployeeIdQueryParams(BaseModel):
    """Query parameter validation for delete_policy_acknowledgements_employee_id"""
    employee_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPayStubsIdQueryParams(BaseModel):
    """Query parameter validation for get_pay_stubs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTimeOffRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_time_off_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPolicyAcknowledgementsEmployeeIdQueryParams(BaseModel):
    """Query parameter validation for get_policy_acknowledgements_employee_id"""
    employee_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetPerformanceReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_performance_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
