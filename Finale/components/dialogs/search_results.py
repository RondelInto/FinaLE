# components/dialogs/search_results.py
import tkinter as tk
from config import COLORS


class SearchResultsDialog:
    def __init__(self, parent, search_results, app):
        self.parent = parent
        self.results = search_results
        self.app = app

        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Search Results")
        self.dialog.geometry("800x600")
        self.dialog.configure(bg=COLORS["background"])
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.create_widgets()
        self.center_dialog()

    def center_dialog(self):
        """Center dialog on screen"""
        self.dialog.update_idletasks()
        width = self.dialog.winfo_width()
        height = self.dialog.winfo_height()
        x = (self.dialog.winfo_screenwidth() // 2) - (width // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (height // 2)
        self.dialog.geometry(f'{width}x{height}+{x}+{y}')

    def create_widgets(self):
        """Create all widgets for search results"""
        # Title
        title_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        title_frame.pack(fill=tk.X, padx=30, pady=20)

        tk.Label(
            title_frame,
            text="🔍 Search Results",
            font=("Segoe UI", 20, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack()

        # Results count
        count_label = tk.Label(
            title_frame,
            text=f"Found {len(self.results)} result(s)",
            font=("Segoe UI", 12),
            bg=COLORS["background"],
            fg="#666666"
        )
        count_label.pack(pady=(5, 0))

        # Results container
        container = tk.Frame(self.dialog, bg=COLORS["background"])
        container.pack(fill=tk.BOTH, expand=True)

        # Create canvas for scrolling
        canvas = tk.Canvas(
            container,
            bg=COLORS["background"],
            highlightthickness=0
        )
        scrollbar = tk.Scrollbar(
            container,
            orient="vertical",
            command=canvas.yview
        )

        # Create scrollable frame
        results_frame = tk.Frame(canvas, bg=COLORS["background"])
        results_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=results_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Display results
        self.display_results(results_frame)

    def display_results(self, parent):
        """Display search results"""
        if not self.results:
            self.show_empty_results(parent)
            return

        for book in self.results:
            self.create_result_card(book, parent)

    def show_empty_results(self, parent):
        """Show empty results message"""
        empty_frame = tk.Frame(parent, bg=COLORS["background"])
        empty_frame.pack(fill=tk.BOTH, expand=True, pady=100)

        tk.Label(
            empty_frame,
            text="🔍",
            font=("Segoe UI", 72),
            bg=COLORS["background"],
            fg=COLORS["light"]
        ).pack()

        tk.Label(
            empty_frame,
            text="No books found",
            font=("Segoe UI", 16),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(pady=10)

        tk.Label(
            empty_frame,
            text="Try different search terms",
            font=("Segoe UI", 12),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack()

    def create_result_card(self, book, parent):
        """Create a search result card"""
        from dialogs.book_details import BookDetailsDialog

        card = tk.Frame(
            parent,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        card.pack(fill=tk.X, padx=20, pady=10)

        # Book info (left side)
        info_frame = tk.Frame(card, bg="white")
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=15)

        # Title
        tk.Label(
            info_frame,
            text=book.title,
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg=COLORS["text"]
        ).pack(anchor="w")

        # Author and details
        details_frame = tk.Frame(info_frame, bg="white")
        details_frame.pack(anchor="w", pady=5)

        tk.Label(
            details_frame,
            text=f"by {book.author}",
            font=("Segoe UI", 11),
            bg="white",
            fg="#666666"
        ).pack(side=tk.LEFT)

        tk.Label(
            details_frame,
            text=f" • {book.publisher}, {book.year}",
            font=("Segoe UI", 10),
            bg="white",
            fg="#666666"
        ).pack(side=tk.LEFT, padx=(10, 0))

        # Description
        if book.description:
            description = book.description[:150] + "..." if len(book.description) > 150 else book.description
            tk.Label(
                info_frame,
                text=description,
                font=("Segoe UI", 9),
                bg="white",
                fg="#666666",
                wraplength=500,
                justify="left"
            ).pack(anchor="w", pady=(5, 0))

        # View button (right side)
        button_frame = tk.Frame(card, bg="white")
        button_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=20)

        view_button = tk.Button(
            button_frame,
            text="View Details",
            font=("Segoe UI", 10, "bold"),
            bg=COLORS["primary"],
            fg="white",
            activebackground=COLORS["secondary"],
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=lambda b=book: self.view_book_details(b)
        )
        view_button.pack(anchor="center", pady=50)

    def view_book_details(self, book):
        """Open book details dialog"""
        from dialogs.book_details import BookDetailsDialog
        BookDetailsDialog(self.dialog, book, self.app)