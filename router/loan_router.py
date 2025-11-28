from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from schemas import LoanCreate, LoanUpdate, LoanResponse
from services.loan_service import (
    get_loans,
    get_loan,
    create_loan,
    update_loan,
    delete_loan,
)
from auth import get_current_active_user, require_role
from models import User, UserRole

router = APIRouter(prefix="/api/loans", tags=["loans"])


@router.get("", response_model=List[LoanResponse])
def list_loans(
    skip: int = 0,
    limit: int = 100,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """List loans (users see only their own, admins see all)"""
    if current_user.role != UserRole.ADMIN:
        user_id = current_user.id
    return get_loans(db, skip=skip, limit=limit, user_id=user_id)


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan_by_id(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get loan by ID"""
    db_loan = get_loan(db, loan_id)
    if not db_loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Loan not found"
        )
    # Users can only see their own loans
    if current_user.role != UserRole.ADMIN and db_loan.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions"
        )
    return db_loan


@router.post("", response_model=LoanResponse, status_code=201)
def create_new_loan(
    loan: LoanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a new loan"""
    target_user_id = current_user.id
    if loan.user_id:
        if current_user.role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only admins can create loans for other users",
            )
        target_user_id = loan.user_id

    return create_loan(db, loan, target_user_id)


@router.put("/{loan_id}", response_model=LoanResponse)
def update_loan_by_id(
    loan_id: int,
    loan_update: LoanUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN])),
):
    """Update a loan (Admin only)"""
    return update_loan(db, loan_id, loan_update)


@router.delete("/{loan_id}", status_code=204)
def delete_loan_by_id(
    loan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN])),
):
    """Delete a loan (Admin only)"""
    delete_loan(db, loan_id)
    return None
