from datetime                       import datetime
from typing import Any, Optional, override

from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio         import AsyncSession
from sqlalchemy.exc                 import IntegrityError
from sqlalchemy.orm                 import selectinload
from sqlalchemy                     import select, update
from fastapi                        import Depends

from backend.core.exceptions import (
    IncorrectToken,
    InvalidCredentials,
    ActiveUserError, 
    RecordNotFound
    )
from backend.core.token import (
    decode_token, 
    drop_session, 
    refresh_session, 
    store_session, 
    create_token, 
    new_jti
    )
from backend.core.hashing import compare_password
from backend.db.models import Employee, Role, RolePermission
from backend.db.session_helper import as_session
from backend.api.services.base_service import BaseService, ModelType
from shared.schemas import Login
from shared.log_handler import LOG

class EmployeeService(BaseService[Employee]):
    """
    Employee ORM that inherits from BaseService
    
    Functions
    ---------
     - get_employee_with_permissions
     - delete
     - login
     - logout
     - refresh 
    """
    
    
    def __init__(self, session: AsyncSession = Depends(as_session)):
        super().__init__(Employee, session)
    
    async def read(self):
        statement = select(Employee)
        result = (await self.session.execute(statement)).scalars().all()
        data_list = []
        for row in result:
            data_list.append({
                "id":row.id,
                "name":row.name,
                "contact":row.contact,
                "email":row.email
            })
        return data_list


    async def __get_token_claims(self, payload : Employee) -> dict:
        """
        Private get-token helper function,
        utilized by login function
        
        Parameters
        ----------
         - payload : Employee ORM
         
        Returns
        -------
         - dict
             - { "emp_id" : employee_id, "jti" : generated jti, "access_token" : access token str, "refresh_token" : refresh token str }
        """
        
        
        claims : dict[str, Any]= {
            "emp_id" : payload.id,
            "jti"    : await new_jti()
        }
        
        access_token = await create_token(claims, "access")
        refresh_token = await create_token(claims, "refresh")
        claims.update({
            "access_token":access_token,
            "refresh_token":refresh_token
        })
        
        return claims
    
    async def __get_permissions(self, payload : Employee) -> dict:
        """
        Private get permissions helper function,
        utilized by login to get all user permissions
        
        Parameters
        ----------
        
         - payload : Employee ORM
         
        Returns
        -------
         - dict = {"permission_1": {permissions : dict} }
        """
        
        
        permissions = {}
        
        for role_perm in payload.role.role_permission:
            permissions[role_perm.permission.code] = {
                "resource":role_perm.permission.resource,
                "action":role_perm.permission.action,
                "category":role_perm.permission.category
            }
    
        return permissions
    
    async def get_employee_with_permissions(self, payload : str):
        return await self.session.execute(
            select(Employee)
                .where(Employee.id == payload)
                    .options(
                         selectinload(Employee.role)
                        .selectinload(Role.role_permission)
                        .selectinload(RolePermission.permission)
                    )
                .order_by(Employee.id)
        )
        
    async def delete(self, primary_key, **kwargs):
        
        authorization = kwargs['authorization']
        
        if primary_key == authorization["emp_id"]:
            raise ActiveUserError
        
        await super().delete(primary_key)
    
    async def login(self, payload : Login):
        """
        Employee log-in function, 
        only logs in if payload employee exists

        Parameters
        ----------
         - user_input : Login
             - Incoming json payload to login

        Returns
        -------
         - Dict 
             - Contains access_token, refresh_token, token_type and role

        Raises
        ------
         - EmployeeNotFound(id)
         - InvalidCredentials
        """    
        login = (await self.get_employee_with_permissions(payload.id)).scalar_one_or_none()

        if not login:
            raise RecordNotFound(self.model.__name__, payload.id)
        if not compare_password(login.pwd_hash, payload.pwd_hash):
            raise InvalidCredentials
        
        claims = await self.__get_token_claims(login)
        permissions = await self.__get_permissions(login)
        
        await store_session(claims, permissions)
        await self.session.execute(
            update(Employee)
            .where(Employee.id == payload.id)
            .values(last_login=datetime.now())
            .returning(Employee.last_login)
        )

        return {
            "access_token":claims["access_token"], 
            "refresh_token":claims["refresh_token"], 
            "token_type":"bearer",
            "role": login.role.name
        }
        
    async def logout(self, authorization : HTTPAuthorizationCredentials):
        token = await decode_token(authorization.credentials)
        await drop_session(token["jti"])

    async def refresh(self, authorization : str) -> Optional[str]:
        
        token = await decode_token(authorization)
        
        if token["type"] != "refresh":
            raise IncorrectToken
        
        refresh_employee = (await self.get_employee_with_permissions(token["emp_id"])).scalar_one_or_none()
        
        if not refresh_employee:
            raise RecordNotFound(self.model, token["emp_id"])
        
        new_claims = {
            "emp_id" : token["emp_id"],
            "jti"    : token["jti"]
        }
        
        access_token = await create_token(new_claims, "access")
        await refresh_session(token["jti"])
        
        return access_token
    
    async def update_information(self, primary_key: Any, payload: dict) -> Optional[ModelType]:
        
        # Will do this mamaya i promise
        return await super().update(primary_key, payload)