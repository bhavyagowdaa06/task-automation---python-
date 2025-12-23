import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import shutil
from pathlib import Path
from datetime import datetime
import threading

class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image File Organizer")
        self.root.geometry("700x600")
        self.root.configure(bg="#f5f7fa")
        
        # Make window resizable
        self.root.minsize(600, 500)
        
        # Set application icon (using default tkinter icon for simplicity)
        try:
            self.root.iconbitmap(default='icon.ico')
        except:
            pass
        
        # Variables
        self.source_path = tk.StringVar()
        self.destination_path = tk.StringVar()
        self.status_text = tk.StringVar(value="Ready to organize your images!")
        self.file_count = tk.IntVar(value=0)
        
        # Apply modern theme
        self.setup_styles()
        
        # Create UI
        self.create_widgets()
        
    def setup_styles(self):
        """Configure custom styles for widgets"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure colors
        self.bg_color = "#f5f7fa"
        self.primary_color = "#4a6fa5"
        self.secondary_color = "#166088"
        self.accent_color = "#4fc3a1"
        self.text_color = "#333333"
        self.light_text = "#666666"
        
        # Button styles
        self.style.configure("Primary.TButton", 
                            background=self.primary_color,
                            foreground="white",
                            borderwidth=0,
                            focuscolor="none",
                            font=("Segoe UI", 10, "bold"),
                            padding=10)
        self.style.map("Primary.TButton",
                      background=[("active", self.secondary_color)])
        
        self.style.configure("Accent.TButton", 
                            background=self.accent_color,
                            foreground="white",
                            borderwidth=0,
                            focuscolor="none",
                            font=("Segoe UI", 10, "bold"),
                            padding=10)
        self.style.map("Accent.TButton",
                      background=[("active", "#3daa8a")])
        
        # Label styles
        self.style.configure("Title.TLabel",
                            font=("Segoe UI", 18, "bold"),
                            background=self.bg_color,
                            foreground=self.primary_color)
        
        self.style.configure("Subtitle.TLabel",
                            font=("Segoe UI", 12),
                            background=self.bg_color,
                            foreground=self.light_text)
        
        self.style.configure("Status.TLabel",
                            font=("Segoe UI", 10),
                            background=self.bg_color,
                            foreground=self.text_color)
        
        # Frame styles
        self.style.configure("Card.TFrame",
                            background="white",
                            relief="flat",
                            borderwidth=1)
        
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container with padding
        main_container = ttk.Frame(self.root, padding="20")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header section
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text="📁 Image File Organizer", style="Title.TLabel")
        title_label.pack(anchor=tk.W)
        
        subtitle_label = ttk.Label(header_frame, 
                                  text="Easily move JPG/JPEG images from one folder to another", 
                                  style="Subtitle.TLabel")
        subtitle_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Source folder selection card
        source_card = ttk.Frame(main_container, style="Card.TFrame", padding="20")
        source_card.pack(fill=tk.X, pady=(0, 15))
        
        source_label = ttk.Label(source_card, text="Source Folder", 
                                font=("Segoe UI", 11, "bold"),
                                background="white",
                                foreground=self.text_color)
        source_label.pack(anchor=tk.W, pady=(0, 10))
        
        source_input_frame = ttk.Frame(source_card, style="Card.TFrame")
        source_input_frame.pack(fill=tk.X)
        
        source_entry = ttk.Entry(source_input_frame, textvariable=self.source_path, font=("Segoe UI", 10))
        source_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10), pady=10)
        
        source_btn = ttk.Button(source_input_frame, text="Browse", 
                               command=self.browse_source, style="Primary.TButton")
        source_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=10)
        
        # Destination folder selection card
        dest_card = ttk.Frame(main_container, style="Card.TFrame", padding="20")
        dest_card.pack(fill=tk.X, pady=(0, 15))
        
        dest_label = ttk.Label(dest_card, text="Destination Folder", 
                              font=("Segoe UI", 11, "bold"),
                              background="white",
                              foreground=self.text_color)
        dest_label.pack(anchor=tk.W, pady=(0, 10))
        
        dest_input_frame = ttk.Frame(dest_card, style="Card.TFrame")
        dest_input_frame.pack(fill=tk.X)
        
        dest_entry = ttk.Entry(dest_input_frame, textvariable=self.destination_path, font=("Segoe UI", 10))
        dest_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10), pady=10)
        
        dest_btn = ttk.Button(dest_input_frame, text="Browse", 
                             command=self.browse_destination, style="Primary.TButton")
        dest_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=10)
        
        # Action buttons frame
        action_frame = ttk.Frame(main_container)
        action_frame.pack(fill=tk.X, pady=(20, 10))
        
        organize_btn = ttk.Button(action_frame, text="📦 Organize JPG Files", 
                                 command=self.organize_files, style="Accent.TButton",
                                 width=25)
        organize_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(action_frame, text="🔄 Clear All", 
                              command=self.clear_all, style="Primary.TButton",
                              width=15)
        clear_btn.pack(side=tk.LEFT)
        
        # File preview section
        preview_card = ttk.Frame(main_container, style="Card.TFrame", padding="20")
        preview_card.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        preview_label = ttk.Label(preview_card, text="File Preview", 
                                 font=("Segoe UI", 11, "bold"),
                                 background="white",
                                 foreground=self.text_color)
        preview_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Create a frame for the preview text with scrollbar
        preview_container = ttk.Frame(preview_card, style="Card.TFrame")
        preview_container.pack(fill=tk.BOTH, expand=True)
        
        # Add scrollbar to preview text
        scrollbar = ttk.Scrollbar(preview_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.preview_text = tk.Text(preview_container, 
                                   height=10, 
                                   font=("Consolas", 9),
                                   yscrollcommand=scrollbar.set,
                                   bg="#f9f9f9",
                                   relief="flat",
                                   padx=10,
                                   pady=10)
        self.preview_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.preview_text.yview)
        
        # Add initial message to preview
        self.preview_text.insert(tk.END, "Files to be moved will appear here...\n")
        self.preview_text.config(state=tk.DISABLED)
        
        # Status bar
        status_frame = ttk.Frame(main_container, style="Card.TFrame", padding="10")
        status_frame.pack(fill=tk.X, pady=(0, 5))
        
        status_icon = ttk.Label(status_frame, text="📊", font=("Segoe UI", 12), background="white")
        status_icon.pack(side=tk.LEFT, padx=(0, 10))
        
        status_label = ttk.Label(status_frame, textvariable=self.status_text, style="Status.TLabel")
        status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        file_count_label = ttk.Label(status_frame, textvariable=self.file_count, 
                                    font=("Segoe UI", 11, "bold"),
                                    background="white",
                                    foreground=self.primary_color)
        file_count_label.pack(side=tk.RIGHT)
        
        file_count_text = ttk.Label(status_frame, text="Files to move:", 
                                   font=("Segoe UI", 10),
                                   background="white",
                                   foreground=self.light_text)
        file_count_text.pack(side=tk.RIGHT, padx=(0, 5))
        
        # Footer
        footer_frame = ttk.Frame(main_container)
        footer_frame.pack(fill=tk.X, pady=(10, 0))
        
        footer_label = ttk.Label(footer_frame, 
                                text="Task 3: Task Automation with Python Scripts | Made with ❤️",
                                font=("Segoe UI", 9),
                                background=self.bg_color,
                                foreground=self.light_text)
        footer_label.pack(anchor=tk.CENTER)
    
    def browse_source(self):
        """Open dialog to select source folder"""
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_path.set(folder)
            self.update_file_preview()
    
    def browse_destination(self):
        """Open dialog to select destination folder"""
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.destination_path.set(folder)
    
    def update_file_preview(self):
        """Update the preview text with JPG files found in source folder"""
        source = self.source_path.get()
        
        if not source or not os.path.exists(source):
            return
        
        # Clear preview text
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete(1.0, tk.END)
        
        # Find JPG files
        jpg_files = []
        for ext in ["*.jpg", "*.jpeg", "*.JPG", "*.JPEG"]:
            jpg_files.extend(Path(source).glob(ext))
        
        # Update file count
        self.file_count.set(len(jpg_files))
        
        if jpg_files:
            self.preview_text.insert(tk.END, f"Found {len(jpg_files)} JPG/JPEG file(s):\n\n")
            for i, file in enumerate(jpg_files, 1):
                file_size = os.path.getsize(file) / 1024  # Convert to KB
                self.preview_text.insert(tk.END, f"{i}. {file.name} ({file_size:.1f} KB)\n")
            self.status_text.set(f"Found {len(jpg_files)} JPG/JPEG file(s) ready to organize")
        else:
            self.preview_text.insert(tk.END, "No JPG/JPEG files found in the selected folder.")
            self.status_text.set("No JPG/JPEG files found in the selected folder.")
        
        self.preview_text.config(state=tk.DISABLED)
    
    def organize_files(self):
        """Move JPG files from source to destination folder"""
        source = self.source_path.get()
        destination = self.destination_path.get()
        
        # Validate inputs
        if not source or not destination:
            messagebox.showwarning("Missing Information", 
                                  "Please select both source and destination folders.")
            return
        
        if not os.path.exists(source):
            messagebox.showerror("Error", "Source folder does not exist.")
            return
        
        # Create destination folder if it doesn't exist
        if not os.path.exists(destination):
            try:
                os.makedirs(destination)
            except Exception as e:
                messagebox.showerror("Error", f"Cannot create destination folder: {str(e)}")
                return
        
        # Find JPG files
        jpg_files = []
        for ext in ["*.jpg", "*.jpeg", "*.JPG", "*.JPEG"]:
            jpg_files.extend(Path(source).glob(ext))
        
        if not jpg_files:
            messagebox.showinfo("No Files", "No JPG/JPEG files found in the source folder.")
            return
        
        # Confirm operation
        confirm = messagebox.askyesno("Confirm", 
                                     f"Move {len(jpg_files)} JPG/JPEG file(s) from:\n\n"
                                     f"{source}\n\nto:\n\n{destination}?")
        
        if not confirm:
            return
        
        # Start file organization in a separate thread to keep UI responsive
        self.status_text.set(f"Moving {len(jpg_files)} file(s)...")
        self.root.update()
        
        # Use threading to avoid freezing the GUI
        thread = threading.Thread(target=self.move_files_thread, args=(jpg_files, destination))
        thread.start()
    
    def move_files_thread(self, jpg_files, destination):
        """Thread function to move files without freezing the GUI"""
        moved_count = 0
        errors = []
        
        for file in jpg_files:
            try:
                dest_path = os.path.join(destination, file.name)
                
                # Handle duplicate file names
                counter = 1
                while os.path.exists(dest_path):
                    name, ext = os.path.splitext(file.name)
                    dest_path = os.path.join(destination, f"{name}_{counter}{ext}")
                    counter += 1
                
                # Move the file
                shutil.move(str(file), dest_path)
                moved_count += 1
                
                # Update status in the main thread
                self.root.after(0, self.update_status_progress, moved_count, len(jpg_files))
                
            except Exception as e:
                errors.append(f"{file.name}: {str(e)}")
        
        # Show completion message
        self.root.after(0, self.show_completion_message, moved_count, len(jpg_files), errors)
    
    def update_status_progress(self, moved, total):
        """Update status during file movement"""
        self.status_text.set(f"Moving files... {moved}/{total}")
    
    def show_completion_message(self, moved_count, total_count, errors):
        """Show completion message after file organization"""
        if errors:
            error_msg = f"Moved {moved_count} out of {total_count} file(s).\n\n"
            error_msg += f"Encountered {len(errors)} error(s):\n"
            for error in errors[:5]:  # Show first 5 errors
                error_msg += f"• {error}\n"
            
            if len(errors) > 5:
                error_msg += f"... and {len(errors)-5} more errors."
            
            messagebox.showwarning("Completed with Errors", error_msg)
        else:
            messagebox.showinfo("Success", f"Successfully moved {moved_count} JPG/JPEG file(s)!")
        
        # Update status
        self.status_text.set(f"Moved {moved_count} of {total_count} file(s)")
        
        # Reset preview
        self.update_file_preview()
    
    def clear_all(self):
        """Clear all selections and reset the application"""
        self.source_path.set("")
        self.destination_path.set("")
        self.status_text.set("Ready to organize your images!")
        self.file_count.set(0)
        
        # Clear preview text
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete(1.0, tk.END)
        self.preview_text.insert(tk.END, "Files to be moved will appear here...\n")
        self.preview_text.config(state=tk.DISABLED)


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = FileOrganizerApp(root)
    
    # Center the window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()