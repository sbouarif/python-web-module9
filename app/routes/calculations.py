from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.calculation import Calculation
from app.models.user import User
from app.operations.factory import CalculationFactory
from app.operations.summary import calculation_summary
from app.routes.users import current_user
from app.schemas.calculation import CalculationCreate, CalculationRead, CalculationUpdate

router = APIRouter(prefix="/calculations", tags=["calculations"])


@router.get("", response_model=list[CalculationRead])
def browse_calculations(
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return db.query(Calculation).filter(
        Calculation.user_id == user.id
    ).order_by(Calculation.id).all()


@router.get("/summary")
def summary(
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    calculations = db.query(Calculation).filter(
        Calculation.user_id == user.id
    ).all()
    return calculation_summary(calculations)


@router.get("/{calculation_id}", response_model=CalculationRead)
def read_calculation(
    calculation_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id,
        Calculation.user_id == user.id,
    ).first()
    if not calculation:
        raise HTTPException(status_code=404, detail="Calculation not found")
    return calculation


@router.post("", response_model=CalculationRead, status_code=201)
def add_calculation(
    data: CalculationCreate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    try:
        result = CalculationFactory.calculate(data)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    calculation = Calculation(
        user_id=user.id,
        a=data.a,
        b=data.b,
        type=data.type.value,
        result=result,
    )
    db.add(calculation)
    db.commit()
    db.refresh(calculation)
    return calculation


@router.put("/{calculation_id}", response_model=CalculationRead)
def edit_calculation(
    calculation_id: int,
    data: CalculationUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id,
        Calculation.user_id == user.id,
    ).first()
    if not calculation:
        raise HTTPException(status_code=404, detail="Calculation not found")

    try:
        result = CalculationFactory.calculate(data)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    calculation.a = data.a
    calculation.b = data.b
    calculation.type = data.type.value
    calculation.result = result
    db.commit()
    db.refresh(calculation)
    return calculation


@router.delete("/{calculation_id}", status_code=204)
def delete_calculation(
    calculation_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id,
        Calculation.user_id == user.id,
    ).first()
    if not calculation:
        raise HTTPException(status_code=404, detail="Calculation not found")

    db.delete(calculation)
    db.commit()
