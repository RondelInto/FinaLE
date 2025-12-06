# components/dialogs/category_editor.py
import tkinter as tk
from tkinter import messagebox
from config import COLORS


class CategoryEditorDialog:
    def __init__(self, parent, app, mode="create", category=None):
        self.parent = parent
        self.app = app
        self.mode = mode
        self.category = category
        self.result = False

        # Create dialog window
        self.dialog = tk.Toplevel(parent)

        if mode == "create":
            self.dialog.title("Create New Category")
        else:
            self.dialog.title(f"Edit Category: {category.name}")

        self.dialog.geometry("500x400")
        self.dialog.configure(bg=COLORS["background"])
        self.dialog.transient(parent)
        self.dialog.grab_set()

        # Color options
        self.color_options = [
            "#4B0082", "#7A3BA3", "#10B981", "#3B82F6",
            "#F59E0B", "#EF4444", "#8B5CF6", "#EC4899",
            "#06B6D4", "#84CC16", "#F97316", "#6366F1"
        ]

        self.selected_color = tk.StringVar()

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
        """Create all widgets for category editor"""
        # Title
        title_text = "Create New Category" if self.mode == "create" else "Edit Category"
        title_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        title_frame.pack(fill=tk.X, padx=30, pady=20)

        tk.Label(
            title_frame,
            text=title_text,
            font=("Segoe UI", 20, "bold"),
            bg=COLORS["background"],
            fg=COLORS["primary"]
        ).pack()

        # Form container
        form_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        form_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 20))

        # Category Name
        self.create_name_section(form_frame)

        # Color Selection
        self.create_color_section(form_frame)

        # Book Count (for edit mode)
        if self.mode == "edit":
            self.create_book_count_section(form_frame)

        # Action buttons
        self.create_action_buttons()

    def create_name_section(self, parent):
        """Create category name input section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Category Name:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        self.name_var = tk.StringVar()

        # Set existing name for edit mode
        if self.mode == "edit" and self.category:
            self.name_var.set(self.category.name)
            self.selected_color.set(self.category.color)

        name_entry = tk.Entry(
            section_frame,
            textvariable=self.name_var,
            font=("Segoe UI", 11),
            bg="white",
            fg=COLORS["text"],
            relief="solid",
            borderwidth=1
        )
        name_entry.pack(fill=tk.X, pady=(0, 5))

        # Validation label
        self.name_error_label = tk.Label(
            section_frame,
            text="",
            font=("Segoe UI", 9),
            bg=COLORS["background"],
            fg=COLORS["danger"]
        )
        self.name_error_label.pack(anchor="w")

    def create_color_section(self, parent):
        """Create color selection section"""
        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text="Category Color:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w", pady=(0, 10))

        # Color grid
        color_grid = tk.Frame(section_frame, bg=COLORS["background"])
        color_grid.pack()

        # Set default color if not editing
        if self.mode == "create" and not self.selected_color.get():
            self.selected_color.set(self.color_options[0])

        # Create color buttons
        self.color_buttons = []
        for i, color in enumerate(self.color_options):
            row = i // 6
            col = i % 6

            color_button = tk.Button(
                color_grid,
                text="",
                bg=color,
                activebackground=color,
                relief="solid",
                borderwidth=3,
                width=3,
                height=2,
                cursor="hand2",
                command=lambda c=color: self.select_color(c)
            )
            color_button.grid(row=row, column=col, padx=5, pady=5)
            self.color_buttons.append(color_button)

            # Highlight selected color
            if color == self.selected_color.get():
                color_button.config(borderwidth=4, relief="raised")

        # Selected color preview
        preview_frame = tk.Frame(section_frame, bg=COLORS["background"])
        preview_frame.pack(anchor="w", pady=(15, 0))

        tk.Label(
            preview_frame,
            text="Selected Color:",
            font=("Segoe UI", 10),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.color_preview = tk.Frame(
            preview_frame,
            bg=self.selected_color.get() or self.color_options[0],
            width=50,
            height=25
        )
        self.color_preview.pack(side=tk.LEFT)
        self.color_preview.pack_propagate(False)

    def create_book_count_section(self, parent):
        """Create book count display (readonly)"""
        if not self.category:
            return

        section_frame = tk.Frame(parent, bg=COLORS["background"])
        section_frame.pack(fill=tk.X, pady=(0, 20))

        tk.Label(
            section_frame,
            text=f"Books in this category: {self.category.book_count}",
            font=("Segoe UI", 11),
            bg=COLORS["background"],
            fg=COLORS["text"]
        ).pack(anchor="w")

    def create_action_buttons(self):
        """Create action buttons"""
        buttons_frame = tk.Frame(self.dialog, bg=COLORS["background"])
        buttons_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

        # Delete button for edit mode
        if self.mode == "edit":
            delete_button = tk.Button(
                buttons_frame,
                text="Delete",
                font=("Segoe UI", 10),
                bg=COLORS["danger"],
                fg="white",
                activebackground=COLORS["danger"],
                activeforeground="white",
                relief="flat",
                padx=20,
                pady=8,
                cursor="hand2",
                command=self.delete_category
            )
            delete_button.pack(side=tk.LEFT, padx=(0, 10))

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
        save_text = "Create" if self.mode == "create" else "Save Changes"
        save_button = tk.Button(
            buttons_frame,
            text=save_text,
            font=("Segoe UI", 10, "bold"),
            bg=COLORS["success"],
            fg="white",
            activebackground=COLORS["success"],
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.save_category
        )
        save_button.pack(side=tk.LEFT)

    def select_color(self, color):
        """Select a color"""
        self.selected_color.set(color)

        # Update color preview
        self.color_preview.config(bg=color)

        # Update button borders
        for i, button in enumerate(self.color_buttons):
            if self.color_options[i] == color:
                button.config(borderwidth=4, relief="raised")
            else:
                button.config(borderwidth=3, relief="solid")

    def validate_input(self):
        """Validate category input"""
        name = self.name_var.get().strip()
        color = self.selected_color.get()

        # Clear previous error
        self.name_error_label.config(text="")

        # Check name
        if not name:
            self.name_error_label.config(text="Category name is required")
            return False

        if len(name) < 2:
            self.name_error_label.config(text="Category name must be at least 2 characters")
            return False

        if len(name) > 50:
            self.name_error_label.config(text="Category name must be 50 characters or less")
            return False

        # Check for duplicate names
        existing_categories = self.app.category_service.get_all_categories()
        if self.mode == "create":
            if any(cat.name.lower() == name.lower() for cat in existing_categories):
                self.name_error_label.config(text="Category name already exists")
                return False
        else:
            if any(cat.name.lower() == name.lower() and cat.name != self.category.name
                   for cat in existing_categories):
                self.name_error_label.config(text="Category name already exists")
                return False

        # Check color
        if not color:
            messagebox.showwarning("Validation Error", "Please select a color")
            return False

        return True

    def save_category(self):
        """Save category"""
        if not self.validate_input():
            return

        name = self.name_var.get().strip()
        color = self.selected_color.get()

        try:
            if self.mode == "create":
                # Create new category
                category = self.app.category_service.create_category(name, color)
                if category:
                    self.result = True
                    self.dialog.destroy()
                    messagebox.showinfo(
                        "Success",
                        f"Category '{name}' created successfully!"
                    )
                else:
                    messagebox.showerror(
                        "Error",
                        "Failed to create category. Name might already exist."
                    )
            else:
                # Update existing category
                if self.category:
                    old_name = self.category.name
                    category = self.app.category_service.update_category(
                        old_name, name, color
                    )

                    if category:
                        # Update books that use this category
                        books = self.app.book_service.get_all_books()
                        for book in books:
                            if old_name in book.categories:
                                index = book.categories.index(old_name)
                                book.categories[index] = name

                        self.result = True
                        self.dialog.destroy()
                        messagebox.showinfo(
                            "Success",
                            "Category updated successfully!"
                        )
                    else:
                        messagebox.showerror(
                            "Error",
                            "Failed to update category. Name might already exist."
                        )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"An error occurred: {str(e)}"
            )

    def delete_category(self):
        """Delete category with confirmation"""
        if not self.category:
            return

        response = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete the category '{self.category.name}'?\n"
            f"This will remove it from {self.category.book_count} book(s)."
        )

        if response:
            success = self.app.category_service.delete_category(self.category.name)
            if success:
                # Update books that had this category
                books = self.app.book_service.get_all_books()
                for book in books:
                    if self.category.name in book.categories:
                        book.categories.remove(self.category.name)
                        if not book.categories:
                            book.categories.append("General")

                self.result = True
                self.dialog.destroy()
                messagebox.showinfo(
                    "Success",
                    f"Category '{self.category.name}' deleted successfully!"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "Failed to delete category"
                )