# services/category_service.py
from typing import List, Optional, Dict, Any
from models import Category
from utils.sample_data import generate_sample_categories
import json
import os


class CategoryService:
    def __init__(self, data_file: str = "categories_data.json"):
        self.categories: List[Category] = []
        self.data_file = data_file
        self.load_data()

    def load_data(self):
        """Load categories from file or generate sample data"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.categories = [Category(**cat_data) for cat_data in data]
            except (json.JSONDecodeError, FileNotFoundError):
                self.categories = generate_sample_categories()
        else:
            self.categories = generate_sample_categories()

    def save_data(self):
        """Save categories to file"""
        data = []
        for category in self.categories:
            cat_dict = {
                'name': category.name,
                'color': category.color,
                'book_count': category.book_count
            }
            data.append(cat_dict)

        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def get_all_categories(self) -> List[Category]:
        """Get all categories"""
        return self.categories

    def get_category_by_name(self, name: str) -> Optional[Category]:
        """Get a category by name"""
        for category in self.categories:
            if category.name == name:
                return category
        return None

    def create_category(self, name: str, color: str) -> Optional[Category]:
        """Create a new category"""
        # Check if category already exists
        if any(cat.name.lower() == name.lower() for cat in self.categories):
            return None

        category = Category(name=name, color=color)
        self.categories.append(category)
        self.save_data()
        return category

    def update_category(self, old_name: str, new_name: str, color: str) -> Optional[Category]:
        """Update an existing category"""
        for i, category in enumerate(self.categories):
            if category.name == old_name:
                # Check if new name conflicts with existing categories
                if new_name != old_name and any(cat.name.lower() == new_name.lower() for cat in self.categories):
                    return None

                self.categories[i].name = new_name
                self.categories[i].color = color
                self.save_data()
                return self.categories[i]
        return None

    def delete_category(self, name: str) -> bool:
        """Delete a category"""
        initial_length = len(self.categories)
        self.categories = [cat for cat in self.categories if cat.name != name]
        if len(self.categories) < initial_length:
            self.save_data()
            return True
        return False

    def update_book_counts(self, book_service) -> None:
        """Update book counts for all categories"""
        # Reset all counts
        for category in self.categories:
            category.book_count = 0

        # Count books in each category
        for book in book_service.get_all_books():
            for category_name in book.categories:
                category = self.get_category_by_name(category_name)
                if category:
                    category.book_count += 1

    def get_category_stats(self) -> Dict[str, Any]:
        """Get category statistics"""
        total_categories = len(self.categories)
        total_books_in_categories = sum(cat.book_count for cat in self.categories)

        # Get top categories
        sorted_categories = sorted(self.categories, key=lambda x: x.book_count, reverse=True)
        top_categories = [(cat.name, cat.book_count) for cat in sorted_categories[:5]]

        return {
            'total_categories': total_categories,
            'total_books_in_categories': total_books_in_categories,
            'top_categories': top_categories
        }