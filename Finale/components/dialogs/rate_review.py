# components/dialogs/rate_review.py
import tkinter as tk
from tkinter import scrolledtext, messagebox
from config import COLORS
from utils.validators import validate_rating


class RateReviewDialog:
    def __init__(self, parent, book, app):
        self.parent = parent
        self.book = book
        self.app = app

        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(f"Rate & Review: {book.title}")
        self.dialog.geometry("500x500")
        self.dialog.configure(bg=COLORS["background"])
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Variables
        self.rating_var = tk.IntVar(value=int(book.rating))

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
        """Create all widgets for rate & review dialog"""
        # Title
        title_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        title_frame.pack(fill=tk.X, padx=30, pady=20)

        tk.Label(
            title_frame,
            text=f"Rate & Review",
            font=("Segoe UI", 20, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack()

        tk.Label(
            title_frame,
            text=self.book.title,
            font=("Segoe UI", 14),
            bg=COLORS["background"],
            fg="#666666"
        ).pack(pady=(5, 0))

        # Form container
        form_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        form_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 20))

        # Rating Section
        self.create_rating_section(form_frame)

        # Review Section
        self.create_review_section(form_frame)

        # Action buttons
        self.create_action_buttons()

    def create_rating_section(self, parent):
        """Create rating section with stars"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Your Rating:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Star rating
        self.stars_frame = tk.Frame(section_frame, bg=COLORS["background"])
        self.stars_frame.pack(anchor="w")

        # Create stars
        self.stars = []
        for i in range(1, 6):
            star = tk.Label(
                self.stars_frame,
                text="★" if i <= self.rating_var.get() else "☆",
                font=("Segoe UI", 32),
                bg=COLORS["background"],
                fg=COLORS["warning"] if i <= self.rating_var.get() else "#cccccc",
                cursor="hand2"
            )
            star.pack(side=tk.LEFT, padx=2)
            star.bind("<Button-1>", lambda e, idx=i: self.set_rating(idx))
            self.stars.append(star)

        # Rating label
        self.rating_label = tk.Label(
            section_frame,
            text=f"({self.rating_var.get()}/5)",
            font=("Segoe UI", 12),
            bg=COLORS["background"],
            fg=COLORS["text"]
        )
        self.rating_label.pack(anchor="w", pady=(10, 0))

    def create_review_section(self, parent):
        """Create review text section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Your Review:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Review text area
        self.review_text = scrolledtext.ScrolledText(
            section_frame,
            font=("Segoe UI", 10),
            height=8,
            bg="white",
            fg=COLORS["text"],
            relief="solid",
            borderwidth=1
        )
        self.review_text.pack(fill=tk.BOTH, expand=True)

        # Insert existing review if any
        if self.book.review:
            self.review_text.insert("1.0", self.book.review)

        # Character counter
        self.char_count_label = tk.Label(
            section_frame,
            text="0/2000 characters",
            font=("Segoe UI", 8),
            bg=COLORS["background"],
            fg="#666666"
        )
        self.char_count_label.pack(anchor="e", pady=(5, 0))

        # Bind character count update
        self.review_text.bind("<KeyRelease>", self.update_char_count)
        self.update_char_count()

    def create_action_buttons(self):
        """Create action buttons"""
        buttons_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        buttons_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        # Cancel button
        cancel_button = tk.Button(
            buttons_frame,
            text="Cancel",
            font=("Segoe UI", 10),
            bg=COLORS["light"],
            fg=COLORS["text"],
            activebackground=COLORS["accent"],
            activeforeground=COLORS["text"],
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.dialog.destroy
        )
        cancel_button.pack(side=tk.LEFT, padx=(0, 10))

        # Submit button
        submit_button = tk.Button(
            buttons_frame,
            text="Submit Review",
            font=("Segoe UI", 10, "bold"),
            bg=COLORS["success"],
            fg="white",
            activebackground=COLORS["success"],
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.submit_review
        )
        submit_button.pack(side=tk.LEFT)

    def set_rating(self, rating):
        """Set rating and update stars"""
        self.rating_var.set(rating)

        # Update star display
        for i, star in enumerate(self.stars):
            if i < rating:
                star.config(text="★", fg=COLORS["warning"])
            else:
                star.config(text="☆", fg="#cccccc")

        # Update rating label
        self.rating_label.config(text=f"({rating}/5)")

    def update_char_count(self, event=None):
        """Update character count"""
        text = self.review_text.get("1.0", "end-1c")
        char_count = len(text)
        self.char_count_label.config(
            text=f"{char_count}/2000 characters"
        )

        # Change color if near limit
        if char_count > 1900:
            self.char_count_label.config(fg=COLORS["danger"])
        elif char_count > 1500:
            self.char_count_label.config(fg=COLORS["warning"])
        else:
            self.char_count_label.config(fg="#666666")

    def submit_review(self):
        """Submit rating and review"""
        try:
            # Get values
            rating = self.rating_var.get()
            review = self.review_text.get("1.0", tk.END).strip()

            # Validate rating
            rating_valid, rating_msg = validate_rating(str(rating))
            if not rating_valid:
                messagebox.showerror("Validation Error", rating_msg)
                return

            # Validate review length
            if len(review) > 2000:
                messagebox.showwarning(
                    "Review Too Long",
                    "Review must be 2000 characters or less"
                )
                return

            # Update book
            updates = {
                'rating': float(rating),
                'review': review
            }

            success = self.app.book_service.update_book(
                self.book.id,
                updates
            )

            if success:
                # Refresh app
                self.app.refresh_all()

                # Close dialog
                self.dialog.destroy()

                # Show success message
                messagebox.showinfo(
                    "Success",
                    "Review submitted successfully!"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "Failed to submit review"
                )

        except ValueError as e:
            messagebox.showerror(
                "Invalid Input",
                f"Please check your input values: {str(e)}"
            )
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"An error occurred: {str(e)}"
            )