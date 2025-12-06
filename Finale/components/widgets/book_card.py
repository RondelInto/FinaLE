import tkinter as tk
from config import COLORS, STATUS_COLORS

class BookCard:
    def __init__(self, parent, book, app):
        self.parent = parent
        self.book = book
        self.app = app

        # Create book card frame
        self.frame = tk.Frame(
            parent,
            bg="white",
            relief="solid",
            borderwidth=1,
            width=250,
            height=350
        )
        self.frame.grid_propagate(False)

        self.create_widgets()

    def create_widgets(self):
        # Book cover (placeholder)
        cover_frame = tk.Frame(
            self.frame,
            bg="#f0f0f0",
            width=200,
            height=200
        )
        cover_frame.place(x=25, y=20)
        cover_frame.pack_propagate(False)

        # Book icon
        cover_label = tk.Label(
            cover_frame,
            text="📚",
            font=("Segoe UI", 48),
            bg="#f0f0f0"
        )
        cover_label.pack(expand=True)

        # Status indicator (safe access with default)
        book_status = getattr(self.book, 'status', 'Unknown')
        status_indicator = tk.Frame(
            self.frame,
            bg=STATUS_COLORS.get(book_status, COLORS.get("light", "#cccccc")),
            width=100,
            height=4
        )
        status_indicator.place(x=75, y=230)

        # Book title (safe truncation)
        book_title = getattr(self.book, 'title', 'Unknown Title')
        title_text = book_title[:25] + ("..." if len(book_title) > 25 else "")
        title_label = tk.Label(
            self.frame,
            text=title_text,
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=COLORS.get("text", "#000000"),
            wraplength=220
        )
        title_label.place(x=15, y=240)

        # Author (safe truncation)
        book_author = getattr(self.book, 'author', 'Unknown Author')
        author_text = f"by {book_author[:20]}{'...' if len(book_author) > 20 else ''}"
        author_label = tk.Label(
            self.frame,
            text=author_text,
            font=("Segoe UI", 9),
            bg="white",
            fg="#666666"
        )
        author_label.place(x=15, y=265)

        # Progress bar for reading books (only if status is "Reading" and progress is valid)
        book_progress = getattr(self.book, 'progress', 0)
        if book_status == "Reading" and isinstance(book_progress, (int, float)) and 0 <= book_progress <= 100:
            progress_frame = tk.Frame(
                self.frame,
                bg="#e0e0e0",
                width=200,
                height=6
            )
            progress_frame.place(x=25, y=290)

            progress_width = int(200 * (book_progress / 100)) if book_progress > 0 else 0
            progress_bar = tk.Frame(
                progress_frame,
                bg=COLORS.get("primary", "#4B0082"),
                width=progress_width,
                height=6
            )
            progress_bar.place(x=0, y=0)

            # Progress percentage
            tk.Label(
                self.frame,
                text=f"{int(book_progress)}%",
                font=("Segoe UI", 8),
                bg="white",
                fg=COLORS.get("text", "#000000")
            ).place(x=195, y=285, anchor="ne")

        # Rating stars (only if rating is valid)
        book_rating = getattr(self.book, 'rating', 0)
        if isinstance(book_rating, (int, float)) and 0 < book_rating <= 5:
            full_stars = int(book_rating)
            empty_stars = 5 - full_stars
            stars = "⭐" * full_stars + "☆" * empty_stars
            tk.Label(
                self.frame,
                text=stars,
                font=("Segoe UI", 12),
                bg="white",
                fg=COLORS.get("warning", "#ffc107")
            ).place(x=15, y=305)

        # View details button
        view_btn = tk.Button(
            self.frame,
            text="View Details",
            font=("Segoe UI", 9),
            bg=COLORS.get("primary", "#4B0082"),
            fg="white",
            activebackground=COLORS.get("secondary", "#7A3BA3"),
            activeforeground="white",
            relief="flat",
            padx=15,
            pady=2,
            cursor="hand2",
            command=self.show_details
        )
        view_btn.place(x=70, y=310)

    def show_details(self):
        try:
            from dialogs.book_details import BookDetailsDialog
            BookDetailsDialog(self.app.root, self.book, self.app)
        except ImportError as e:
            # Handle missing dialog module gracefully (e.g., show error message)
            tk.messagebox.showerror("Error", f"Could not load book details dialog: {e}")
