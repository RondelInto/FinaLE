# components/dialogs/book_details.py
import tkinter as tk
from tkinter import scrolledtext
from config import COLORS, STATUS_COLORS
from dialogs.track_progress import TrackProgressDialog
from dialogs.rate_review import RateReviewDialog


class BookDetailsDialog:
    def __init__(self, parent, book, app):
        self.parent = parent
        self.book = book
        self.app = app

        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(f"Book Details: {book.title}")
        self.dialog.geometry("900x700")
        self.dialog.configure(bg=COLORS["background"])
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Make dialog modal
        self.dialog.focus_set()

        self.create_widgets()

        # Center dialog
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
        """Create all widgets for book details dialog"""
        # Create main container with scroll
        main_container = tk.Frame(self.dialog, bg=COLORS["background"])
        main_container.pack(fill=tk.BOTH, expand=True)

        # Create canvas for scrolling
        canvas = tk.Canvas(
            main_container,
            bg=COLORS["background"],
            highlightthickness=0
        )
        scrollbar = tk.Scrollbar(
            main_container,
            orient="vertical",
            command=canvas.yview
        )

        # Create scrollable frame
        content_frame = tk.Frame(canvas, bg=COLORS["background"])
        content_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Book cover and info section
        self.create_book_header(content_frame)

        # Action buttons
        self.create_action_buttons(content_frame)

        # Book details sections
        self.create_details_sections(content_frame)

    def create_book_header(self, parent):
        """Create book header with cover and basic info"""
        header_frame = tk.Frame(parent, bg=COLORS["background"])
        header_frame.pack(fill=tk.X, padx=30, pady=20)

        # Cover placeholder (left)
        cover_frame = tk.Frame(
            header_frame,
            bg="#f0f0f0",
            width=180,
            height=240
        )
        cover_frame.pack(side=tk.LEFT)
        cover_frame.pack_propagate(False)

        # Book icon
        tk.Label(
            cover_frame,
            text="📚",
            font=("Segoe UI", 72),
            bg="#f0f0f0"
        ).pack(expand=True)

        # Book info (right)
        info_frame = tk.Frame(header_frame, bg=COLORS["background"])
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=30)

        # Title
        tk.Label(
            info_frame,
            text=self.book.title,
            font=("Segoe UI", 24, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"],
            wraplength=600
        ).pack(anchor="w", pady=(0, 10))

        # Author
        tk.Label(
            info_frame,
            text=f"by {self.book.author}",
            font=("Segoe UI", 16),
            bg=COLORS["background"],
            fg="#666666"
        ).pack(anchor="w", pady=(0, 20))

        # Metadata grid
        metadata_frame = tk.Frame(info_frame, bg=COLORS["background"])
        metadata_frame.pack(anchor="w", pady=(0, 20))

        metadata = [
            ("Publisher:", self.book.publisher),
            ("Genre:", self.book.genre),
            ("ISBN:", self.book.isbn),
            ("Year:", str(self.book.year)),
            ("Status:", self.book.status)
        ]

        for i, (label, value) in enumerate(metadata):
            if i % 2 == 0:
                row_frame = tk.Frame(metadata_frame, bg=COLORS["background"])
                row_frame.pack(anchor="w", pady=2)

            tk.Label(
                row_frame,
                text=label,
                font=("Segoe UI", 10, "bold"),
                bg=COLORS["background"],
                fg=COLORS["text"],
                width=10,
                anchor="w"
            ).pack(side=tk.LEFT)

            tk.Label(
                row_frame,
                text=value if value else "N/A",
                font=("Segoe UI", 10),
                bg=COLORS["background"],
                fg="#666666",
                width=25,
                anchor="w"
            ).pack(side=tk.LEFT, padx=(0, 20))

    def create_action_buttons(self, parent):
        """Create action buttons"""
        actions_frame = tk.Frame(parent, bg=COLORS["background"])
        actions_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        # Track Progress button
        progress_button = tk.Button(
            actions_frame,
            text="📖 Track Reading Progress",
            font=("Segoe UI", 11, "bold"),
            bg=COLORS["primary"],
            fg="white",
            activebackground=COLORS["secondary"],
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.track_progress
        )
        progress_button.pack(side=tk.LEFT, padx=(0, 15))

        # Rate & Review button
        review_button = tk.Button(
            actions_frame,
            text="⭐ Rate & Review",
            font=("Segoe UI", 11, "bold"),
            bg=COLORS["warning"],
            fg="white",
            activebackground=COLORS["warning"],
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.rate_review
        )
        review_button.pack(side=tk.LEFT)

    def create_details_sections(self, parent):
        """Create detailed information sections"""
        # Description section
        self.create_description_section(parent)

        # Reading progress section
        self.create_progress_section(parent)

        # Review section (if exists)
        if self.book.review or self.book.rating > 0:
            self.create_review_section(parent)

        # Notes section (if exists)
        if self.book.notes:
            self.create_notes_section(parent)

        # Categories section
        self.create_categories_section(parent)

    def create_description_section(self, parent):
        """Create book description section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Description",
            font=("Segoe UI", 16, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack(anchor="w", pady=(0, 10))

        # Description text
        desc_text = scrolledtext.ScrolledText(
            section_frame,
            font=("Segoe UI", 10),
            height=6,
            bg="white",
            fg=COLORS["text"],
            relief="solid",
            borderwidth=1,
            wrap=tk.WORD
        )
        desc_text.pack(fill=tk.X)

        # Insert description
        description = self.book.description if self.book.description else "No description available."
        desc_text.insert("1.0", description)
        desc_text.config(state="disabled")

    def create_progress_section(self, parent):
        """Create reading progress section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Reading Progress",
            font=("Segoe UI", 16, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack(anchor="w", pady=(0, 10))

        # Progress bar container
        progress_container = tk.Frame(
            section_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            height=30
        )
        progress_container.pack(fill=tk.X, pady=5)
        progress_container.pack_propagate(False)

        # Progress bar
        progress_width = min(self.book.progress, 100)
        progress_bar = tk.Frame(
            progress_container,
            bg=STATUS_COLORS.get(self.book.status, COLORS["primary"]),
            width=f"{progress_width}%"
        )
        progress_bar.place(x=0, y=0, relheight=1)

        # Progress label
        progress_label = tk.Label(
            progress_container,
            text=f"{self.book.progress}%",
            font=("Segoe UI", 10, "bold"),
            bg=progress_bar["bg"],
            fg="white"
        )
        progress_label.place(relx=0.5, rely=0.5, anchor="center")

        # Pages and dates info
        info_frame = tk.Frame(section_frame, bg=COLORS["background"])
        info_frame.pack(anchor="w", pady=5)

        if self.book.total_pages > 0:
            tk.Label(
                info_frame,
                text=f"Pages: {self.book.current_page} / {self.book.total_pages}",
                font=("Segoe UI", 10),
                bg=COLORS["background"],
                fg="#666666"
            ).pack(side=tk.LEFT)

        if self.book.start_date:
            tk.Label(
                info_frame,
                text=f" • Started: {self.book.start_date}",
                font=("Segoe UI", 10),
                bg=COLORS["background"],
                fg="#666666"
            ).pack(side=tk.LEFT, padx=(10, 0))

        if self.book.finish_date:
            tk.Label(
                info_frame,
                text=f" • Finished: {self.book.finish_date}",
                font=("Segoe UI", 10),
                bg=COLORS["background"],
                fg="#666666"
            ).pack(side=tk.LEFT, padx=(10, 0))

    def create_review_section(self, parent):
        """Create review section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Your Review",
            font=("Segoe UI", 16, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack(anchor="w", pady=(0, 10))

        # Rating stars
        if self.book.rating > 0:
            stars_frame = tk.Frame(section_frame, bg=COLORS["background"])
            stars_frame.pack(anchor="w", pady=(0, 10))

            # Create star display
            full_stars = int(self.book.rating)
            half_star = 1 if self.book.rating - full_stars >= 0.5 else 0
            empty_stars = 5 - full_stars - half_star

            stars = "★" * full_stars
            if half_star:
                stars += "½"
            stars += "☆" * empty_stars

            tk.Label(
                stars_frame,
                text=stars,
                font=("Segoe UI", 20),
                bg=COLORS["background"],
                fg=COLORS["warning"]
            ).pack(side=tk.LEFT, padx=(0, 10))

            tk.Label(
                stars_frame,
                text=f"({self.book.rating:.1f}/5.0)",
                font=("Segoe UI", 12),
                bg=COLORS["background"],
                fg=COLORS["text"]
            ).pack(side=tk.LEFT)

        # Review text
        if self.book.review:
            review_text = scrolledtext.ScrolledText(
                section_frame,
                font=("Segoe UI", 10),
                height=4,
                bg="white",
                fg=COLORS["text"],
                relief="solid",
                borderwidth=1,
                wrap=tk.WORD
            )
            review_text.pack(fill=tk.X)
            review_text.insert("1.0", self.book.review)
            review_text.config(state="disabled")

    def create_notes_section(self, parent):
        """Create personal notes section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Your Notes",
            font=("Segoe UI", 16, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack(anchor="w", pady=(0, 10))

        notes_text = scrolledtext.ScrolledText(
            section_frame,
            font=("Segoe UI", 10),
            height=4,
            bg="white",
            fg=COLORS["text"],
            relief="solid",
            borderwidth=1,
            wrap=tk.WORD
        )
        notes_text.pack(fill=tk.X)
        notes_text.insert("1.0", self.book.notes)
        notes_text.config(state="disabled")

    def create_categories_section(self, parent):
        """Create categories section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Categories",
            font=("Segoe UI", 16, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack(anchor="w", pady=(0, 10))

        # Categories display
        categories_frame = tk.Frame(section_frame, bg=COLORS["background"])
        categories_frame.pack(anchor="w")

        for category_name in self.book.categories:
            category = self.app.category_service.get_category_by_name(category_name)
            if category:
                # Create category badge
                badge = tk.Label(
                    categories_frame,
                    text=category.name,
                    font=("Segoe UI", 9, "bold"),
                    bg=category.color,
                    fg="white",
                    padx=10,
                    pady=3
                )
                badge.pack(side=tk.LEFT, padx=(0, 10), pady=5)

    def track_progress(self):
        """Open track progress dialog"""
        self.dialog.destroy()
        TrackProgressDialog(self.parent, self.book, self.app)

    def rate_review(self):
        """Open rate & review dialog"""
        self.dialog.destroy()
        RateReviewDialog(self.parent, self.book, self.app)