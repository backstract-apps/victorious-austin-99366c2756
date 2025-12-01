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


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def get_ticket_types_id(db: Session, id: int):

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))

    ticket_types_one = query.first()

    ticket_types_one = (
        (
            ticket_types_one.to_dict()
            if hasattr(ticket_types_one, "to_dict")
            else vars(ticket_types_one)
        )
        if ticket_types_one
        else ticket_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_one": ticket_types_one},
    }
    return res


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_ticket_types(db: Session, raw_data: schemas.PostTicketTypes):
    event_id: int = raw_data.event_id
    name: str = raw_data.name
    price: float = raw_data.price
    quantity_available: int = raw_data.quantity_available
    is_active: int = raw_data.is_active
    sales_end: str = raw_data.sales_end
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "price": price,
        "event_id": event_id,
        "is_active": is_active,
        "sales_end": sales_end,
        "created_at": created_at,
        "quantity_available": quantity_available,
    }
    new_ticket_types = models.TicketTypes(**record_to_be_added)
    db.add(new_ticket_types)
    db.commit()
    db.refresh(new_ticket_types)
    ticket_types_inserted_record = new_ticket_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_inserted_record": ticket_types_inserted_record},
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


async def get_ticket_types(db: Session):

    query = db.query(models.TicketTypes)

    ticket_types_all = query.all()
    ticket_types_all = (
        [new_data.to_dict() for new_data in ticket_types_all]
        if ticket_types_all
        else ticket_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_all": ticket_types_all},
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    organizer_id: int = raw_data.organizer_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    start_date: str = convert_to_datetime(raw_data.start_date)
    location_type: str = raw_data.location_type
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "status": status,
        "created_at": created_at,
        "start_date": start_date,
        "organizer_id": organizer_id,
        "location_type": location_type,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    organizer_id: int = raw_data.organizer_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    start_date: str = convert_to_datetime(raw_data.start_date)
    location_type: str = raw_data.location_type
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "status": status,
            "created_at": created_at,
            "start_date": start_date,
            "organizer_id": organizer_id,
            "location_type": location_type,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
    }
    return res


async def post_tickets(db: Session, raw_data: schemas.PostTickets):
    booking_id: int = raw_data.booking_id
    ticket_type_id: int = raw_data.ticket_type_id
    qr_code_hash: str = raw_data.qr_code_hash
    is_checked_in: int = raw_data.is_checked_in
    checked_in_at: str = convert_to_datetime(raw_data.checked_in_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "booking_id": booking_id,
        "created_at": created_at,
        "qr_code_hash": qr_code_hash,
        "checked_in_at": checked_in_at,
        "is_checked_in": is_checked_in,
        "ticket_type_id": ticket_type_id,
    }
    new_tickets = models.Tickets(**record_to_be_added)
    db.add(new_tickets)
    db.commit()
    db.refresh(new_tickets)
    tickets_inserted_record = new_tickets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_inserted_record": tickets_inserted_record},
    }
    return res


async def put_tickets_id(db: Session, raw_data: schemas.PutTicketsId):
    id: int = raw_data.id
    booking_id: int = raw_data.booking_id
    ticket_type_id: int = raw_data.ticket_type_id
    qr_code_hash: str = raw_data.qr_code_hash
    is_checked_in: int = raw_data.is_checked_in
    checked_in_at: str = convert_to_datetime(raw_data.checked_in_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))
    tickets_edited_record = query.first()

    if tickets_edited_record:
        for key, value in {
            "id": id,
            "booking_id": booking_id,
            "created_at": created_at,
            "qr_code_hash": qr_code_hash,
            "checked_in_at": checked_in_at,
            "is_checked_in": is_checked_in,
            "ticket_type_id": ticket_type_id,
        }.items():
            setattr(tickets_edited_record, key, value)

        db.commit()
        db.refresh(tickets_edited_record)

        tickets_edited_record = (
            tickets_edited_record.to_dict()
            if hasattr(tickets_edited_record, "to_dict")
            else vars(tickets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_edited_record": tickets_edited_record},
    }
    return res


async def delete_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tickets_deleted = record_to_delete.to_dict()
    else:
        tickets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_deleted": tickets_deleted},
    }
    return res


async def put_ticket_types_id(db: Session, raw_data: schemas.PutTicketTypesId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    name: str = raw_data.name
    price: float = raw_data.price
    quantity_available: int = raw_data.quantity_available
    is_active: int = raw_data.is_active
    sales_end: str = raw_data.sales_end
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))
    ticket_types_edited_record = query.first()

    if ticket_types_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "event_id": event_id,
            "is_active": is_active,
            "sales_end": sales_end,
            "created_at": created_at,
            "quantity_available": quantity_available,
        }.items():
            setattr(ticket_types_edited_record, key, value)

        db.commit()
        db.refresh(ticket_types_edited_record)

        ticket_types_edited_record = (
            ticket_types_edited_record.to_dict()
            if hasattr(ticket_types_edited_record, "to_dict")
            else vars(ticket_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_edited_record": ticket_types_edited_record},
    }
    return res


async def delete_ticket_types_id(db: Session, id: int):

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ticket_types_deleted = record_to_delete.to_dict()
    else:
        ticket_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_deleted": ticket_types_deleted},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "user_id": user_id,
        "event_id": event_id,
        "created_at": created_at,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()
        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_tickets(db: Session):

    query = db.query(models.Tickets)

    tickets_all = query.all()
    tickets_all = (
        [new_data.to_dict() for new_data in tickets_all] if tickets_all else tickets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_all": tickets_all},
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


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    payment_intent_id: str = raw_data.payment_intent_id
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "total_amount": total_amount,
            "payment_intent_id": payment_intent_id,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    tickets_one = query.first()

    tickets_one = (
        (
            tickets_one.to_dict()
            if hasattr(tickets_one, "to_dict")
            else vars(tickets_one)
        )
        if tickets_one
        else tickets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_one": tickets_one},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    payment_intent_id: str = raw_data.payment_intent_id
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "event_id": event_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "total_amount": total_amount,
        "payment_intent_id": payment_intent_id,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res
