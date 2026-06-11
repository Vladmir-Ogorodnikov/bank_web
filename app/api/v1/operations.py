from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, Query

from sqlalchemy.orm import Session

from app.dependence import get_db, get_cur_user
from app.models import User, Operation
from app.schemas import OperationRequests, OperationResponse, TransferCreateSchema
from app.service import operations as operations_service

router = APIRouter()

@router.post("/operations/income", response_model = OperationResponse)
def add_income(operation : OperationRequests, db: Session = Depends(get_db), current_user: User = Depends(get_cur_user)):
    return operations_service.add_income(db, current_user, operation)





@router.post("/operations/expense", response_model = OperationResponse)
def add_expense(operation : OperationRequests, db: Session = Depends(get_db), current_user: User = Depends(get_cur_user)):
    return operations_service.add_expense(db, current_user, operation)

@router.get("/operations", response_model = List[OperationResponse])
def get_list_operations(
        wallet_id: int | None = Query(None),
        date_from: datetime | None = Query(None),
        date_to: datetime | None = Query(None),
        user : User = Depends(get_cur_user),
        db : Session = Depends(get_db)
)-> List[Operation]:

    return operations_service.get_operation_list(db, user, wallet_id, date_from, date_to)


@router.post("/operations/transfer", response_model = OperationResponse)
async def create_transfer(
        payload: TransferCreateSchema,
        user : User = Depends(get_cur_user),
        db : Session = Depends(get_db)
):
    return await operations_service.transfer_between_wallets(
        db,
        user.id,
        payload.from_wallet_id,
        payload.to_wallet_id,
        payload.amount
    )
