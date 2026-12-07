from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from ..constants import (
    API_PREFIX,
    COLLECTION_PATH,
    EMPLOYEE_ID_PATH,
    DEFAULT_SKIP,
    DEFAULT_LIMIT,
    HTTP_CREATED,
    HTTP_BAD_REQUEST,
    HTTP_NOT_FOUND,
    DUPLICATE_EMAIL_MESSAGE,
    EMPLOYEE_NOT_FOUND_MESSAGE,
    EMPLOYEE_DELETED_MESSAGE,
)

router = APIRouter(prefix=API_PREFIX, tags=["Employees"])


@router.post(
    COLLECTION_PATH,
    response_model=schemas.EmployeeResponse,
    status_code=HTTP_CREATED
)
def create_employee(data: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Employee).filter(
        models.Employee.email == data.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=HTTP_BAD_REQUEST,
            detail=DUPLICATE_EMAIL_MESSAGE
        )

    employee = models.Employee(**data.model_dump())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


@router.get(COLLECTION_PATH, response_model=list[schemas.EmployeeResponse])
def get_employees(
    department: str | None = None,
    skip: int = DEFAULT_SKIP,
    limit: int = DEFAULT_LIMIT,
    db: Session = Depends(get_db)
):
    query = db.query(models.Employee)

    if department:
        query = query.filter(models.Employee.department == department)

    return query.offset(skip).limit(limit).all()


@router.get(EMPLOYEE_ID_PATH, response_model=schemas.EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=HTTP_NOT_FOUND,
            detail=EMPLOYEE_NOT_FOUND_MESSAGE
        )

    return employee


@router.put(EMPLOYEE_ID_PATH, response_model=schemas.EmployeeResponse)
def update_employee(
    employee_id: int,
    data: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=HTTP_NOT_FOUND,
            detail=EMPLOYEE_NOT_FOUND_MESSAGE
        )

    for field, value in data.model_dump().items():
        setattr(employee, field, value)

    db.commit()
    db.refresh(employee)
    return employee


@router.patch(EMPLOYEE_ID_PATH, response_model=schemas.EmployeeResponse)
def partial_update_employee(
    employee_id: int,
    data: schemas.EmployeeUpdate,
    db: Session = Depends(get_db)
):
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=HTTP_NOT_FOUND,
            detail=EMPLOYEE_NOT_FOUND_MESSAGE
        )

    changes = data.model_dump(exclude_unset=True)

    for field, value in changes.items():
        setattr(employee, field, value)

    db.commit()
    db.refresh(employee)
    return employee


@router.delete(EMPLOYEE_ID_PATH)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=HTTP_NOT_FOUND,
            detail=EMPLOYEE_NOT_FOUND_MESSAGE
        )

    db.delete(employee)
    db.commit()
    return {"message": EMPLOYEE_DELETED_MESSAGE}
