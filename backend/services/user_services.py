from backend.db.models import Employee, Permission
from backend.db.session_helper import get_session
from fastapi import APIRouter

from shared.models import FindEmployee, ModelEmployee

user_router = APIRouter()

@user_router.get("/employees")
def read_employees():
     with get_session() as session:
        session_data = session.query(Employee).all()
        employee_data = [{"name":employee.name, 
                          "email":employee.email, 
                          "role":employee.role.name,
                          "permissions":str(employee.role.role_permission)} for employee in session_data]
        
        return employee_data

@user_router.get("/permissions")
def read_permissions():
    with get_session() as session:
        data = session.query(Permission).all()
        
        perms = [{"code":perm.code, "description": perm.description, "resource": perm.resource, "timestamp":perm.created_at} for perm in data]
        return perms
    
    
@user_router.post("/find")
def find_employee(employee: FindEmployee):
    with get_session() as session:
        data = session.query(Employee).filter(Employee.name == employee.name).first()
        
        emp = {
            "name":  data.name,
            "email": data.email
        }
        
        return emp
    
@user_router.post("/create")
def create_employee(employee: ModelEmployee):
    with get_session() as session:
        try:
            session.add(Employee(
                id=employee.employee_id,
                role_id=employee.role,
                name=employee.name,
                pwd_hash="test",
            ))
            return {"Result": "Successfully added employee"}
        except Exception as e:
            return {"error":str(e)}