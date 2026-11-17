from typing import Dict, List
from .models import Book


class Catalog:
    """馆藏图书目录与库存管理模块。"""

    def __init__(self) -> None:
        self._books: Dict[str, Book] = {}

    def add_book(self, isbn: str, title: str, author: str, copies: int = 1) -> Book:
        if not isbn.strip() or not title.strip():
            raise ValueError("ISBN 与书名不能为空")
        if copies <= 0:
            raise ValueError("入库册数必须为正整数")

        if isbn in self._books:
            book = self._books[isbn]
            book.total_copies += copies
            book.available_copies += copies
            return book

        book = Book(
            isbn=isbn.strip(),
            title=title.strip(),
            author=author.strip(),
            total_copies=copies,
            available_copies=copies,
        )
        self._books[book.isbn] = book
        return book

    def get_book(self, isbn: str) -> Book:
        if isbn not in self._books:
            raise KeyError(f"未找到馆藏图书: {isbn}")
        return self._books[isbn]

    def search_books(self, keyword: str) -> List[Book]:
        term = keyword.strip().lower()
        if not term:
            return list(self._books.values())
        return [
            book
            for book in self._books.values()
            if term in book.title.lower()
            or term in book.author.lower()
            or term in book.isbn.lower()
        ]
