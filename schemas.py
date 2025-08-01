from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class PrettyTables(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadPrettyTables(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPrettyTables(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPrettyTablesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

