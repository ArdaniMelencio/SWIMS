from typing import Any, Generic, Optional, Sequence, Type, TypeVar

from shiboken6 import Object
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.exceptions import (
    NoRecords, 
    RecordCreateError, 
    RecordDeleteError, 
    RecordExists, 
    RecordNotFound, 
    RecordUpdateError
    )
from shared.log_handler import LOG

ModelType = TypeVar("ModelType")

class BaseService(Generic[ModelType]):
    """Common CRUD Operations for any SQLAlchemy ORMs"""
    
    def __init__(self, model : Type[ModelType], session: AsyncSession) -> None:
        self.model = model
        self.session = session
    
    async def get(self, primary_key : Any):
        """Single record getter"""
        try:
            return await self.session.get(self.model, primary_key)
        except IntegrityError as e:
            raise RecordNotFound(self.model, primary_key)
            
    async def list_range(self, offset : int = 0, limit : int = 100) -> Sequence[ModelType]:
        """
        Takes a list of selected table. (default span: 0-100)
        
        Parameters
        ----------
         - offset : int -- starting offset of list
         - limit  : int -- range limit of list
         
        Returns
        -------
         - Sequence[ModelType] -- a sequence of model_types
         
        Raises
        ------
         - NoRecords -- when no records are found
        """
        statement = select(self.model).offset(offset).limit(limit)
        result = (await self.session.execute(statement)).scalars().all()
        
        if result == []:
            raise NoRecords
        
        return result

    async def create(self, payload : dict) -> Optional[ModelType]:
        """
        Creates a new record of the given model
        
        Parameters
        ----------
         - payload = dict containing required keys
         
        Returns
        -------
         - Optional[ModelType]
         
        Raises
        ------
         - RecordCreateError
        """
        try:
            if payload.get("id"):
                if await self.get(payload["id"]):
                    raise RecordExists(self.model, payload["id"])
                    
            obj = self.model(**payload)
            
            self.session.add(obj)
            await self.session.flush()
            await self.session.commit()
            return obj
        except IntegrityError as e:
            await self.session.rollback()
            LOG.warning(e)
            raise RecordCreateError(e)

    async def update(self, primary_key : Any, payload : dict) -> Optional[ModelType]:
        """
        Updates a given record of the given model
        
        Parameters
        ----------
         - payload = dict containing required keys
         
        Returns
        -------
         - Optional[ModelType]
         
        Raises
        ------
         - RecordUpdateError
        """
        if not await self.get(primary_key):
            raise NoRecords(primary_key)
        
        try:
            statement = (update(self.model)
                            .where(self.model.id == primary_key) # type: ignore[misc]
                            .values(**payload)
                    )
            
            await self.session.execute(statement)
            await self.session.flush()
            await self.session.commit()
            return await self.get(primary_key)
        except Exception as e:
            
            LOG.critical(e)
            await self.session.rollback()
            raise RecordUpdateError
    
    async def delete(self, primary_key : Any) -> None:
        if not await self.get(primary_key):
            raise RecordNotFound(self.model, primary_key)
        
        try:
            statement = delete(self.model).where(self.model.id == primary_key) # type: ignore[misc]
            await self.session.execute(statement)
        except IntegrityError:
            raise RecordDeleteError(primary_key)