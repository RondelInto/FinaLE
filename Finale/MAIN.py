import tkinter as tk
from tkinter import ttk
import sys
import os

# Adjust path for imports (helps with module resolution)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Fallback for COLORS if config import fails
try:
    from config import COLORS
except ImportError as e:
    print(f"Error importing config: {e}. Using default colors.")
    COLORS = {
        "background": "#f5f5f5",
        "text": "#000000",
        "primary": "#4B0082",
        "secondary": "#7A3BA3",
        "light": "#cccccc"
    }

# Import components with error handling
components_imports = {}
try:
    from components.header import Header
    components_imports['Header'] = Header
except ImportError as e:
    print(f"Error importing Header: {e}")
    components_imports['Header'] = None

try:
    from components.library_tab import LibraryTab
    components_imports['LibraryTab'] = LibraryTab
except ImportError as e:
    print(f"Error importing LibraryTab: {e}")
    components_imports['LibraryTab'] = None

try:
    from components.stats_tab import StatsTab
    components_imports['StatsTab'] = StatsTab
except ImportError as e:
    print(f"Error importing StatsTab: {e}")
    components_imports['StatsTab'] = None

try:
    from components.categories_tab import CategoriesTab
    components_imports['CategoriesTab'] = CategoriesTab
except ImportError as e:
    print(f"Error importing CategoriesTab: {e}")
    components_imports['CategoriesTab'] = None

try:
    from components.add_book_tab import AddBookTab
    components_imports['AddBookTab'] = AddBookTab
except ImportError as e:
    print(f"Error importing AddBookTab: {e}")
    components_imports['AddBookTab'] = None

try:
    from components.search_tab import SearchTab
    components_imports['SearchTab'] = SearchTab
except ImportError as e:
    print(f"Error importing SearchTab: {e}")
    components_imports['SearchTab'] = None

# Import services with error handling
services_imports = {}
try:
    from services.book_service import BookService
    services_imports['BookService'] = BookService
except ImportError as e:
    print(f"Error importing BookService: {e}")
    services_imports['BookService'] = None

try:
    from services.category_service import CategoryService
    services_imports['CategoryService'] = CategoryService
except ImportError as e:
    print(f"Error importing CategoryService: {e}")
    services_imports['CategoryService'] = None

try:
    from services.stats_service import StatsService
    services_imports['StatsService'] = StatsService
except ImportError as e:
    print(f"Error importing StatsService: {e}")
    services_imports['StatsService'] = None

class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Libris Core - Library Management System")
        self.root.geometry("1400x800")
        self.root.configure(bg=COLORS["background"])

        # Initialize services with error handling
        self.book_service = None
        self.category_service = None
        self.stats_service = None

        if services_imports['BookService']:
            try:
                self.book_service = services_imports['BookService']()
                self.book_service.load_sample_data()
            except Exception as e:
                print(f"Error initializing BookService: {e}")

        if services_imports['CategoryService']:
            try:
                self.category_service = services_imports['CategoryService']()
                self.category_service.load_sample_categories()
            except Exception as e:
                print(f"Error initializing CategoryService: {e}")

        if services_imports['StatsService']:
            try:
                self.stats_service = services_imports['StatsService']()
            except Exception as e:
                print(f"Error initializing StatsService: {e}")

        # Create main container
        self.main_container = tk.Frame(self.root, bg=COLORS["background"])
        self.main_container.pack(fill=tk.BOTH, expand=True)

        # Create header (if available)
        self.header = None
        if components_imports['Header']:
            try:
                self.header = components_imports['Header'](self.main_container, self)
            except Exception as e:
                print(f"Error creating Header: {e}")

        # Create main content area
        self.create_content_area()

    def create_content_area(self):
        try:
            # Create notebook for tabs
            self.notebook = ttk.Notebook(self.main_container)
            self.notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

            # Initialize tabs (only if classes are available)
            self.library_tab = None
            self.stats_tab = None
            self.categories_tab = None
            self.add_book_tab = None
            self.search_tab = None

            if components_imports['LibraryTab']:
                try:
                    self.library_tab = components_imports['LibraryTab'](self.notebook, self)
                    self.notebook.add(self.library_tab.frame, text="📚 Library")
                except Exception as e:
                    print(f"Error creating LibraryTab: {e}")

            if components_imports['StatsTab']:
                try:
                    self.stats_tab = components_imports['StatsTab'](self.notebook, self)
                    self.notebook.add(self.stats_tab.frame, text="📊 Statistics")
                except Exception as e:
                    print(f"Error creating StatsTab: {e}")

            if components_imports['CategoriesTab']:
                try:
                    self.categories_tab = components_imports['CategoriesTab'](self.notebook, self)
                    self.notebook.add(self.categories_tab.frame, text="🏷️ Categories")
                except Exception as e:
                    print(f"Error creating CategoriesTab: {e}")

            if components_imports['AddBookTab']:
                try:
                    self.add_book_tab = components_imports['AddBookTab'](self.notebook, self)
                    self.notebook.add(self.add_book_tab.frame, text="➕ Add Book")
                except Exception as e:
                    print(f"Error creating AddBookTab: {e}")

            if components_imports['SearchTab']:
                try:
                    self.search_tab = components_imports['SearchTab'](self.notebook, self)
                    self.notebook.add(self.search_tab.frame, text="🔍 Search")
                except Exception as e:
                    print(f"Error creating SearchTab: {e}")

        except Exception as e:
            print(f"Error creating content area: {e}")
            # Fallback: Show error message in main container
            error_label = tk.Label(self.main_container, text=f"Error loading content: {e}", bg=COLORS["background"], fg="red")
            error_label.pack(pady=20)

    def show_library(self):
        if self.notebook and self.library_tab:
            self.notebook.select(0)
            if hasattr(self.library_tab, 'refresh'):
                self.library_tab.refresh()

    def show_stats(self):
        if self.notebook and self.stats_tab:
            self.notebook.select(1)
            if hasattr(self.stats_tab, 'refresh'):
                self.stats_tab.refresh()

    def show_categories(self):
        if self.notebook and self.categories_tab:
            self.notebook.select(2)
            if hasattr(self.categories_tab, 'refresh'):
                self.categories_tab.refresh()

    def show_add_book(self):
        if self.notebook and self.add_book_tab:
            self.notebook.select(3)

    def show_search(self):
        if self.notebook and self.search_tab:
            self.notebook.select(4)
            if hasattr(self.search_tab, 'refresh'):
                self.search_tab.refresh()

    def refresh_all(self):
        """Refresh all components"""
        if self.library_tab and hasattr(self.library_tab, 'refresh'):
            self.library_tab.refresh()
        if self.stats_tab and hasattr(self.stats_tab, 'refresh'):
            self.stats_tab.refresh()
        if self.categories_tab and hasattr(self.categories_tab, 'refresh'):
            self.categories_tab.refresh()
        if self.search_tab and hasattr(self.search_tab, 'refresh'):
            self.search_tab.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)

    # Center the window (with error handling)
    try:
        root.update_idletasks()
        width = root.winfo_width()
        height = root.winfo_height()
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f'{width}x{height}+{x}+{y}')
    except Exception as e:
        print(f"Error centering window: {e}")

    root.mainloop()
