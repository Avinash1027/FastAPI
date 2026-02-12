from fastapi import APIRouter, status, Depends
from fastapi.exceptions import HTTPException
from src.books.schemas import BookUpdateModel
from src.books.schemas import Book
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from typing import List
from src.books.service import BookService



router=APIRouter()
book_service=BookService()
@router.get("/",response_model=List[Book])
async def read_books(session: AsyncSession= Depends(get_session)):
    """Read all books"""
    books= await book_service.get_all_books(session)
    return books


@router.post('/',status_code=201, response_model=Book)
async def create_book(book_data: Book, session: AsyncSession = Depends(get_session)) -> dict:
    """Create a new book"""
    new_book=await book_service.create_book(book_data,session)
    # books.append(book)
    return new_book

@router.get('/{book_id}')
async def read_book(book_id: int, session: AsyncSession=Depends(get_session)):
    """Read a book"""
    select_book=await book_service.get_book(book_id,session)
    if select_book:
        return select_book
    else:
        raise HTTPException(status_code=404)

@router.patch('/{book_id}')
async def update_book(book_id: int, update_data: BookUpdateModel, session: AsyncSession=Depends(get_session)):
    """"update book """
    updated_book=await book_service.update_book(book_id,update_data,session)
    if updated_book:
        return updated_book
    else:
        raise HTTPException(status_code=404, detail="Book not found")


@router.delete('/{book_id}',status_code=204)
async def delete_book(book_id: int, session:AsyncSession = Depends(get_session)):
    """delete a book"""
    deleted_book=await book_service.delete_book(book_id, session)
    if not deleted_book:
        raise HTTPException(status_code=404, detail="Book not found")
    return

