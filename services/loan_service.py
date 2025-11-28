from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from models import Loan, Book, User
from schemas import LoanCreate, LoanUpdate

def get_loans(db: Session, skip: int = 0, limit: int = 100, user_id: Optional[int] = None) -> List[Loan]:
    query = db.query(Loan)
    if user_id:
        query = query.filter(Loan.user_id == user_id)
    return query.offset(skip).limit(limit).all()

def get_loan(db: Session, loan_id: int) -> Optional[Loan]:
    return db.query(Loan).filter(Loan.id == loan_id).first()

def create_loan(db: Session, loan: LoanCreate, user_id: int) -> Loan:
    # Check if book exists and is available
    book = db.query(Book).filter(Book.id == loan.book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    if book.status != "available":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book is not available"
        )
    
    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Create loan
    db_loan = Loan(
        user_id=user_id,
        book_id=loan.book_id,
        due_date=loan.due_date,
        status="active"
    )
    
    # Update book status
    book.status = "borrowed"
    
    db.add(db_loan)
    db.commit()
    db.refresh(db_loan)
    return db_loan

def update_loan(db: Session, loan_id: int, loan_update: LoanUpdate) -> Loan:
    db_loan = get_loan(db, loan_id)
    if not db_loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan not found"
        )
    
    update_data = loan_update.model_dump(exclude_unset=True)
    
    # If returning the book
    if "return_date" in update_data and update_data["return_date"]:
        db_loan.status = "returned"
        # Update book status back to available
        book = db.query(Book).filter(Book.id == db_loan.book_id).first()
        if book:
            book.status = "available"
    
    for field, value in update_data.items():
        setattr(db_loan, field, value)
    
    db.commit()
    db.refresh(db_loan)
    return db_loan

def delete_loan(db: Session, loan_id: int) -> bool:
    db_loan = get_loan(db, loan_id)
    if not db_loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan not found"
        )
    
    # Update book status if loan is active
    if db_loan.status == "active":
        book = db.query(Book).filter(Book.id == db_loan.book_id).first()
        if book:
            book.status = "available"
    
    db.delete(db_loan)
    db.commit()
    return True

