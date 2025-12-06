# components/dialogs/track_progress.py
import tkinter as tk
from tkinter import scrolledtext, messagebox
from config import COLORS, STATUS_COLORS
from utils.validators import validate_pages
from datetime import datetime


class TrackProgressDialog:
    def __init__(self, parent, book, app):
        self.parent = parent
        self.book = book
        self.app = app

        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(f"Track Progress: {book.title}")
        self.dialog.geometry("600x600")
        self.dialog.configure(bg=COLORS["background"])
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Variables
        self.status_var = tk.StringVar(value=book.status)
        self.progress_var = tk.IntVar(value=book.progress)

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
        """Create all widgets for track progress dialog"""
        # Title
        title_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        title_frame.pack(fill=tk.X, padx=30, pady=20)

        tk.Label(
            title_frame,
            text=f"Track Reading Progress",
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

        # Reading Status
        self.create_status_section(form_frame)

        # Progress Section
        self.create_progress_section(form_frame)

        # Pages Section
        self.create_pages_section(form_frame)

        # Notes Section
        self.create_notes_section(form_frame)

        # Action buttons
        self.create_action_buttons()

    def create_status_section(self, parent):
        """Create reading status section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Reading Status:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Status options
        status_options = [
            ("📚 Not Started", "Not Started"),
            ("📖 Reading", "Reading"),
            ("✅ Completed", "Completed"),
            ("⏸️ On Hold", "On Hold")
        ]

        for text, value in status_options:
            frame = tk.Frame(section_frame, bg=COLORS["background"])
            frame.pack(anchor="w", pady=2)

            rb = tk.Radiobutton(
                frame,
                text=text,
                variable=self.status_var,
                value=value,
                bg=COLORS["background"],
                fg=COLORS["text"],
                selectcolor=STATUS_COLORS[value],
                activebackground=COLORS["background"],
                font=("Segoe UI", 10)
            )
            rb.pack(side=tk.LEFT)

    def create_progress_section(self, parent):
        """Create progress slider section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        # Progress label
        self.progress_label = tk.Label(
            section_frame,
            text=f"Progress: {self.progress_var.get()}%",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        )
        self.progress_label.pack(anchor="w", pady=(0, 10))

        # Progress slider
        progress_slider = tk.Scale(
            section_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.progress_var,
            length=400,
            bg=COLORS["background"],
            fg=COLORS["text"],
            highlightthickness=0,
            command=self.update_progress_label
        )
        progress_slider.pack(anchor="w")

        # Quick percentage buttons
        buttons_frame = tk.Frame(section_frame, bg=COLORS["background"])
        buttons_frame.pack(anchor="w", pady=(10, 0))

        percentages = [0, 25, 50, 75, 100]
        for percentage in percentages:
            btn = tk.Button(
                buttons_frame,
                text=f"{percentage}%",
                font=("Segoe UI", 9),
                bg=COLORS["light"],
                fg=COLORS["text"],
                activebackground=COLORS["accent"],
                activeforeground=COLORS["text"],
                relief="flat",
                padx=10,
                pady=2,
                cursor="hand2",
                command=lambda p=percentage: self.set_progress(p)
            )
            btn.pack(side=tk.LEFT, padx=(0, 5))

    def create_pages_section(self, parent):
        """Create page numbers section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Page Numbers:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Pages input frame
        pages_frame = tk.Frame(section_frame, bg=COLORS["background"])
        pages_frame.pack(anchor="w")

        # Current page
        tk.Label(
            pages_frame,
            text="Current:",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(side=tk.LEFT)

        self.current_page_var = tk.StringVar(value=str(self.book.current_page))
        current_page_entry = tk.Entry(
            pages_frame,
            textvariable=self.current_page_var,
            font=("Segoe UI", 10),
            width=10
        )
        current_page_entry.pack(side=tk.LEFT, padx=(5, 20))

        # Total pages
        tk.Label(
            pages_frame,
            text="Total:",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(side=tk.LEFT)

        self.total_pages_var = tk.StringVar(value=str(self.book.total_pages))
        total_pages_entry = tk.Entry(
            pages_frame,
            textvariable=self.total_pages_var,
            font=("Segoe UI", 10),
            width=10
        )
        total_pages_entry.pack(side=tk.LEFT, padx=5)

        # Calculate button
        calculate_button = tk.Button(
            pages_frame,
            text="Calculate %",
            font=("Segoe UI", 9),
            bg=COLORS["light"],
            fg=COLORS["text"],
            activebackground=COLORS["accent"],
            activeforeground=COLORS["text"],
            relief="flat",
            padx=10,
            pady=2,
            cursor="hand2",
            command=self.calculate_progress_from_pages
        )
        calculate_button.pack(side=tk.LEFT, padx=(20, 0))

    def create_notes_section(self, parent):
        """Create notes section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Notes:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Notes text area
        self.notes_text = scrolledtext.ScrolledText(
            section_frame,
            font=("Segoe UI", 10),
            height=6,
            bg="white",
            fg=COLORS["text"],
            relief="solid",
            borderwidth=1
        )
        self.notes_text.pack(fill=tk.BOTH, expand=True)
        self.notes_text.insert("1.0", self.book.notes)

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

        # Save button
        save_button = tk.Button(
            buttons_frame,
            text="Save Progress",
            font=("Segoe UI", 10, "bold"),
            bg=COLORS["success"],
            fg="white",
            activebackground=COLORS["success"],
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.save_progress
        )
        save_button.pack(side=tk.LEFT)

    def update_progress_label(self, value):
        """Update progress label when slider moves"""
        self.progress_label.config(text=f"Progress: {value}%")

    def set_progress(self, percentage):
        """Set progress to specific percentage"""
        self.progress_var.set(percentage)
        self.update_progress_label(percentage)

    def calculate_progress_from_pages(self):
        """Calculate progress percentage from page numbers"""
        try:
            current = int(self.current_page_var.get())
            total = int(self.total_pages_var.get())

            if total <= 0:
                messagebox.showwarning(
                    "Invalid Input",
                    "Total pages must be greater than 0"
                )
                return

            if current < 0:
                messagebox.showwarning(
                    "Invalid Input",
                    "Current page cannot be negative"
                )
                return

            if current > total:
                messagebox.showwarning(
                    "Invalid Input",
                    "Current page cannot exceed total pages"
                )
                return

            percentage = int((current / total) * 100)
            self.set_progress(percentage)

        except ValueError:
            messagebox.showwarning(
                "Invalid Input",
                "Please enter valid numbers for pages"
            )

    def save_progress(self):
        """Save progress updates"""
        try:
            # Get values
            status = self.status_var.get()
            progress = self.progress_var.get()
            current_page = int(self.current_page_var.get())
            total_pages = int(self.total_pages_var.get())
            notes = self.notes_text.get("1.0", tk.END).strip()

            # Validate pages
            pages_valid, pages_msg = validate_pages(
                str(current_page),
                str(total_pages)
            )
            if not pages_valid:
                messagebox.showerror("Validation Error", pages_msg)
                return

            # Prepare updates
            updates = {
                'status': status,
                'progress': progress,
                'current_page': current_page,
                'total_pages': total_pages,
                'notes': notes
            }

            # Update dates based on status
            today = datetime.now().strftime("%Y-%m-%d")

            if status == 'Reading' and not self.book.start_date:
                updates['start_date'] = today

            if status == 'Completed':
                if not self.book.finish_date:
                    updates['finish_date'] = today
                # Auto-set to 100% if completed
                if progress < 100:
                    updates['progress'] = 100
                    updates['current_page'] = total_pages

            # Update book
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
                    "Reading progress updated successfully!"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "Failed to update book progress"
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