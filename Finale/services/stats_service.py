# services/stats_service.py
from typing import List, Dict, Any
from models import Book, Statistics, Achievement
from utils.sample_data import generate_sample_achievements
import random
from datetime import datetime


class StatsService:
    def __init__(self):
        self.achievements = generate_sample_achievements()

    def calculate_statistics(self, books: List[Book]) -> Statistics:
        """Calculate comprehensive statistics from books"""
        if not books:
            return Statistics()

        total_books = len(books)
        completed_books = len([b for b in books if b.status == "Completed"])
        reading_books = len([b for b in books if b.status == "Reading"])

        # Calculate average progress
        total_progress = sum(b.progress for b in books)
        average_progress = total_progress / total_books if total_books > 0 else 0

        # Calculate total pages
        total_pages = sum(b.total_pages for b in books)

        # Find favorite genre
        genre_count = {}
        for book in books:
            for genre in book.genre.split(","):
                genre = genre.strip()
                if genre:
                    genre_count[genre] = genre_count.get(genre, 0) + 1

        favorite_genre = max(genre_count.items(), key=lambda x: x[1])[0] if genre_count else "None"

        # Simulated monthly stats
        current_month = datetime.now().month
        monthly_completed = len([
            b for b in books
            if b.status == "Completed" and b.finish_date
               and datetime.strptime(b.finish_date, "%Y-%m-%d").month == current_month
        ])

        # Simulated reading streak (random for demo)
        reading_streak = random.randint(0, 30)

        return Statistics(
            total_books=total_books,
            completed_books=completed_books,
            reading_books=reading_books,
            average_progress=round(average_progress, 1),
            monthly_completed=monthly_completed,
            reading_streak=reading_streak,
            total_pages=total_pages,
            favorite_genre=favorite_genre
        )

    def check_achievements(self, books: List[Book]) -> List[Achievement]:
        """Check and update achievements based on book data"""
        total_books = len(books)
        completed_books = len([b for b in books if b.status == "Completed"])
        reading_books = len([b for b in books if b.status == "Reading"])

        # Count unique genres
        unique_genres = set()
        for book in books:
            for genre in book.genre.split(","):
                unique_genres.add(genre.strip())

        # Update achievements
        for achievement in self.achievements:
            if achievement.id == "first-book":
                achievement.unlocked = total_books >= 1
            elif achievement.id == "five-books":
                achievement.unlocked = total_books >= 5
            elif achievement.id == "ten-books":
                achievement.unlocked = total_books >= 10
            elif achievement.id == "multitasker":
                achievement.unlocked = reading_books >= 3
            elif achievement.id == "dedicated-reader":
                achievement.unlocked = completed_books >= 5
            elif achievement.id == "genre-master":
                achievement.unlocked = len(unique_genres) >= 5

        return self.achievements

    def get_kpi_data(self, books: List[Book]) -> List[Dict[str, Any]]:
        """Get KPI data for dashboard"""
        stats = self.calculate_statistics(books)

        kpis = [
            {
                "title": "Total Books",
                "value": stats.total_books,
                "icon": "📚",
                "color": "#4B0082",
                "description": "Books in your library"
            },
            {
                "title": "Completed",
                "value": stats.completed_books,
                "icon": "✅",
                "color": "#10B981",
                "description": "Books finished reading"
            },
            {
                "title": "Reading Now",
                "value": stats.reading_books,
                "icon": "📖",
                "color": "#3B82F6",
                "description": "Currently reading"
            },
            {
                "title": "Avg Progress",
                "value": f"{stats.average_progress}%",
                "icon": "📈",
                "color": "#F59E0B",
                "description": "Average reading progress"
            },
            {
                "title": "This Month",
                "value": stats.monthly_completed,
                "icon": "🗓️",
                "color": "#7A3BA3",
                "description": "Books completed this month"
            },
            {
                "title": "Streak",
                "value": f"{stats.reading_streak} days",
                "icon": "🔥",
                "color": "#EF4444",
                "description": "Consecutive reading days"
            },
            {
                "title": "Total Pages",
                "value": stats.total_pages,
                "icon": "📄",
                "color": "#A67AC7",
                "description": "Total pages in library"
            },
            {
                "title": "Top Genre",
                "value": stats.favorite_genre,
                "icon": "🏆",
                "color": "#10B981",
                "description": "Most popular genre"
            }
        ]

        return kpis

    def get_genre_distribution(self, books: List[Book]) -> Dict[str, int]:
        """Get genre distribution for charts"""
        genre_count = {}
        for book in books:
            for genre in book.genre.split(","):
                genre = genre.strip()
                if genre:
                    genre_count[genre] = genre_count.get(genre, 0) + 1
        return genre_count

    def get_reading_timeline(self, books: List[Book]) -> Dict[str, int]:
        """Get reading timeline data (simulated)"""
        timeline = {}
        current_year = datetime.now().year

        for year in range(current_year - 2, current_year + 1):
            timeline[str(year)] = random.randint(1, 10)

        return timeline