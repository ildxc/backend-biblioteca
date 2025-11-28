from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas import BookCreate, BookUpdate, BookResponse
from services.book_service import get_books, get_book, create_book, update_book, delete_book
from auth import get_current_active_user, require_role
from models import User, UserRole

router = APIRouter(prefix="/api/books", tags=["books"])

@router.get("", response_model=List[BookResponse])
def list_books(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all books"""
    return get_books(db, skip=skip, limit=limit)

@router.get("/{book_id}", response_model=BookResponse)
def get_book_by_id(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get book by ID"""
    db_book = get_book(db, book_id)
    if not db_book:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return db_book

@router.post("", response_model=BookResponse, status_code=201)
def create_new_book(
    book: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    """Create a new book (Admin only)"""
    return create_book(db, book)

@router.put("/{book_id}", response_model=BookResponse)
def update_book_by_id(
    book_id: int,
    book_update: BookUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    """Update a book (Admin only)"""
    return update_book(db, book_id, book_update)

@router.delete("/{book_id}", status_code=204)
def delete_book_by_id(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    """Delete a book (Admin only)"""
    delete_book(db, book_id)
    return None

