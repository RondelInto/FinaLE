# models.py
from dataclasses import dataclass, field
from typing import List


@dataclass
class Book:
    id: str
    title: str
    author: str
    publisher: str
    genre: str
    isbn: str
    year: int
    status: str = "Not Started"
    progress: int = 0
    current_page: int = 0
    total_pages: int = 0
    rating: float = 0.0
    review: str = ""
    categories: List[str] = field(default_factory=lambda: ["General"])
    cover_image: str = ""
    description: str = ""
    start_date: str = ""
    finish_date: str = ""
    notes: str = ""

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "publisher": self.publisher,
            "genre": self.genre,
            "isbn": self.isbn,
            "year": self.year,
            "status": self.status,
            "progress": self.progress,
            "current_page": self.current_page,
            "total_pages": self.total_pages,
            "rating": self.rating,
            "review": self.review,
            "categories": self.categories,
            "description": self.description,
            "start_date": self.start_date,
            "finish_date": self.finish_date,
            "notes": self.notes
        }


@dataclass
class Category:
    name: str
    color: str
    book_count: int = 0


@dataclass
class Achievement:
    id: str
    name: str
    description: str
    unlocked: bool = False
    icon: str = "🏆"


@dataclass
class Statistics:
    total_books: int = 0
    completed_books: int = 0
    reading_books: int = 0
    average_progress: float = 0.0
    monthly_completed: int = 0
    reading_streak: int = 0
    total_pages: int = 0
    favorite_genre: str = ""