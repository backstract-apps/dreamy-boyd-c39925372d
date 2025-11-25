from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_loan_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_loan_applications_id"""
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
