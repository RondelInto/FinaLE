# utils/validators.py
import re
from typing import Optional, Tuple


def validate_isbn(isbn: str) -> Tuple[bool, str]:
    """Validate ISBN format"""
    isbn = isbn.replace("-", "").replace(" ", "")

    if len(isbn) == 10:
        # ISBN-10 validation
        if not isbn[:-1].isdigit():
            return False, "ISBN-10 must have 9 digits followed by a digit or X"

        total = 0
        for i in range(9):
            total += int(isbn[i]) * (10 - i)

        check_digit = isbn[9]
        if check_digit == 'X':
            total += 10
        elif check_digit.isdigit():
            total += int(check_digit)
        else:
            return False, "Invalid check digit"

        return total % 11 == 0, "Valid ISBN-10" if total % 11 == 0 else "Invalid ISBN-10"

    elif len(isbn) == 13:
        # ISBN-13 validation
        if not isbn.isdigit():
            return False, "ISBN-13 must contain only digits"

        total = 0
        for i in range(12):
            total += int(isbn[i]) * (1 if i % 2 == 0 else 3)

        check_digit = (10 - (total % 10)) % 10
        return int(isbn[12]) == check_digit, "Valid ISBN-13" if int(isbn[12]) == check_digit else "Invalid ISBN-13"

    return False, "ISBN must be 10 or 13 digits"


def validate_year(year: str) -> Tuple[bool, str]:
    """Validate publication year"""
    try:
        year_int = int(year)
        current_year = datetime.now().year
        if 1000 <= year_int <= current_year + 5:  # Allow future publications up to 5 years
            return True, "Valid year"
        return False, f"Year must be between 1000 and {current_year + 5}"
    except ValueError:
        return False, "Year must be a number"


def validate_pages(current: str, total: str) -> Tuple[bool, str]:
    """Validate page numbers"""
    try:
        current_int = int(current) if current else 0
        total_int = int(total) if total else 0

        if current_int < 0 or total_int < 0:
            return False, "Page numbers cannot be negative"

        if total_int > 0 and current_int > total_int:
            return False, "Current page cannot exceed total pages"

        return True, "Valid page numbers"
    except ValueError:
        return False, "Page numbers must be integers"


def validate_rating(rating: str) -> Tuple[bool, str]:
    """Validate rating (0-5)"""
    try:
        rating_float = float(rating)
        if 0 <= rating_float <= 5:
            return True, "Valid rating"
        return False, "Rating must be between 0 and 5"
    except ValueError:
        return False, "Rating must be a number"


def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))