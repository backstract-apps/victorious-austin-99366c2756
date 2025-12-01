from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    start_date: Optional[Any]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadEvents(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    start_date: Optional[Any]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    quantity_available: Optional[int]=None
    is_active: Optional[int]=None
    sales_end: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadTicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    quantity_available: Optional[int]=None
    is_active: Optional[int]=None
    sales_end: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    payment_intent_id: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    payment_intent_id: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tickets(BaseModel):
    booking_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    qr_code_hash: Optional[str]=None
    is_checked_in: Optional[int]=None
    checked_in_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadTickets(BaseModel):
    booking_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    qr_code_hash: Optional[str]=None
    is_checked_in: Optional[int]=None
    checked_in_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    quantity_available: Optional[int]=None
    is_active: Optional[int]=None
    sales_end: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    start_date: Optional[str]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: int = Field(...)
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    start_date: Optional[str]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTickets(BaseModel):
    booking_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    qr_code_hash: Optional[str]=None
    is_checked_in: Optional[int]=None
    checked_in_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketsId(BaseModel):
    id: int = Field(...)
    booking_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    qr_code_hash: Optional[str]=None
    is_checked_in: Optional[int]=None
    checked_in_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketTypesId(BaseModel):
    id: int = Field(...)
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    quantity_available: Optional[int]=None
    is_active: Optional[int]=None
    sales_end: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    payment_intent_id: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    payment_intent_id: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTicketTypesIdQueryParams(BaseModel):
    """Query parameter validation for get_ticket_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTicketsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTicketTypesIdQueryParams(BaseModel):
    """Query parameter validation for delete_ticket_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTicketsIdQueryParams(BaseModel):
    """Query parameter validation for get_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
