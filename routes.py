from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/pretty_tables/')
async def get_pretty_tables(db: Session = Depends(get_db)):
    try:
        return await service.get_pretty_tables(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/pretty_tables/id')
async def get_pretty_tables_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_pretty_tables_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/pretty_tables/')
async def post_pretty_tables(raw_data: schemas.PostPrettyTables, db: Session = Depends(get_db)):
    try:
        return await service.post_pretty_tables(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/pretty_tables/id/')
async def put_pretty_tables_id(raw_data: schemas.PutPrettyTablesId, db: Session = Depends(get_db)):
    try:
        return await service.put_pretty_tables_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/pretty_tables/id')
async def delete_pretty_tables_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_pretty_tables_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

