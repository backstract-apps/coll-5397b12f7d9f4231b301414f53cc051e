from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_pretty_tables(db: Session):

    query = db.query(models.PrettyTables)

    pretty_tables_all = query.all()
    pretty_tables_all = (
        [new_data.to_dict() for new_data in pretty_tables_all]
        if pretty_tables_all
        else pretty_tables_all
    )
    res = {
        "pretty_tables_all": pretty_tables_all,
    }
    return res


async def get_pretty_tables_id(db: Session, id: int):

    query = db.query(models.PrettyTables)
    query = query.filter(and_(models.PrettyTables.id == id))

    pretty_tables_one = query.first()

    pretty_tables_one = (
        (
            pretty_tables_one.to_dict()
            if hasattr(pretty_tables_one, "to_dict")
            else vars(pretty_tables_one)
        )
        if pretty_tables_one
        else pretty_tables_one
    )

    res = {
        "pretty_tables_one": pretty_tables_one,
    }
    return res


async def post_pretty_tables(db: Session, raw_data: schemas.PostPrettyTables):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
    }
    new_pretty_tables = models.PrettyTables(**record_to_be_added)
    db.add(new_pretty_tables)
    db.commit()
    db.refresh(new_pretty_tables)
    pretty_tables_inserted_record = new_pretty_tables.to_dict()

    res = {
        "pretty_tables_inserted_record": pretty_tables_inserted_record,
    }
    return res


async def put_pretty_tables_id(db: Session, raw_data: schemas.PutPrettyTablesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    query = db.query(models.PrettyTables)
    query = query.filter(and_(models.PrettyTables.id == id))
    pretty_tables_edited_record = query.first()

    if pretty_tables_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(pretty_tables_edited_record, key, value)

        db.commit()
        db.refresh(pretty_tables_edited_record)

        pretty_tables_edited_record = (
            pretty_tables_edited_record.to_dict()
            if hasattr(pretty_tables_edited_record, "to_dict")
            else vars(pretty_tables_edited_record)
        )
    res = {
        "pretty_tables_edited_record": pretty_tables_edited_record,
    }
    return res


async def delete_pretty_tables_id(db: Session, id: int):

    query = db.query(models.PrettyTables)
    query = query.filter(and_(models.PrettyTables.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pretty_tables_deleted = record_to_delete.to_dict()
    else:
        pretty_tables_deleted = record_to_delete
    res = {
        "pretty_tables_deleted": pretty_tables_deleted,
    }
    return res
