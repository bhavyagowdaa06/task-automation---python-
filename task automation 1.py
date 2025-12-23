import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import shutil
from pathlib import Path
import threading
import time

class EnhancedFileOrganizer:
    def __init__(self, root):
        self.root = root
        self.root.title("📁 Advanced Image File Organizer")
        self.root.geometry("800x650")
        self.root.configure(bg="#f0f2f5")
        
        # Window settings
        self.root.minsize(700, 550)
        
        # Variables
        self.source_folder = tk.StringVar()
        self.dest_folder = tk.StringVar()
        self.status_var = tk.StringVar(value="👋 Welcome! Select source and destination folders")
        self.file_count = tk.IntVar(value=0)
        self.moved_count = tk.IntVar(value=0)
        
        # File extensions to move
        self.image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
        
        # Progress tracking
        self.is_running = False
        
        # Setup UI
        self.setup_styles()
        self.create_interface()
        
    def setup_styles(self):
        """Configure modern styling"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Color scheme
        self.colors = {
            'bg': "#f0f2f5",
            'primary': "#2d3436",
            'secondary': "#0984e3",
            'accent': "#00b894",
            'success': "#00b894",
            'warning': "#fdcb6e",
            'danger': "#d63031",
            'light': "#ffffff",
            'dark': "#2d3436",
            'gray': "#636e72",
            'light_gray': "#dfe6e9"
        }
        
        # Configure custom styles
        self.style.configure("Header.TLabel", 
                           font=("Segoe UI", 20, "bold"),
                           background=self.colors['bg'],
                           foreground=self.colors['primary'])
        
        self.style.configure("Card.TFrame", 
                           background=self.colors['light'],
                           relief="solid",
                           borderwidth=1)
        
        self.style.configure("Primary.TButton",
                           font=("Segoe UI", 10, "bold"),
                           padding=10,
                           background=self.colors['secondary'],
                           foreground="white")
        
        self.style.map("Primary.TButton",
                      background=[('active', self.colors['primary'])])
        
        self.style.configure("Success.TButton",
                           font=("Segoe UI", 10, "bold"),
                           padding=10,
                           background=self.colors['success'],
                           foreground="white")
        
        self.style.map("Success.TButton",
                      background=[('active', "#00a085")])
        
        self.style.configure("Info.TLabel",
                           font=("Segoe UI", 10),
                           background=self.colors['bg'],
                           foreground=self.colors['gray'])
        
    def create_interface(self):
        """Create all GUI components"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, 
                               text="📸 Image File Organizer", 
                               style="Header.TLabel")
        title_label.pack(anchor=tk.W)
        
        subtitle_label = ttk.Label(header_frame,
                                  text="Move and organize your image files with ease",
                                  font=("Segoe UI", 11),
                                  background=self.colors['bg'],
                                  foreground=self.colors['gray'])
        subtitle_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Source Folder Section
        source_frame = self.create_folder_section(main_frame, 
                                                 "📁 Source Folder", 
                                                 self.source_folder, 
                                                 self.browse_source,
                                                 "Select the folder containing your images")
        
        # Destination Folder Section
        dest_frame = self.create_folder_section(main_frame,
                                               "🎯 Destination Folder", 
                                               self.dest_folder, 
                                               self.browse_destination,
                                               "Select where to move the images")
        
        # File Preview Area
        preview_frame = ttk.LabelFrame(main_frame, 
                                      text="📋 Files Found (Preview)", 
                                      padding="15",
                                      style="Card.TFrame")
        preview_frame.pack(fill=tk.BOTH, expand=True, pady=(15, 15))
        
        # Create scrolled text for file preview
        self.preview_text = scrolledtext.ScrolledText(preview_frame,
                                                     height=8,
                                                     font=("Consolas", 9),
                                                     bg="#f8f9fa",
                                                     relief="flat")
        self.preview_text.pack(fill=tk.BOTH, expand=True)
        self.preview_text.insert(tk.END, "🔍 Select a source folder to see files here...\n\n")
        self.preview_text.insert(tk.END, "Supported formats: " + ", ".join(self.image_extensions))
        self.preview_text.config(state=tk.DISABLED)
        
        # Control Buttons
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Left side buttons
        left_btn_frame = ttk.Frame(control_frame)
        left_btn_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.scan_btn = ttk.Button(left_btn_frame, 
                                  text="🔍 Scan Folder", 
                                  command=self.scan_folder,
                                  style="Primary.TButton")
        self.scan_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Right side buttons
        right_btn_frame = ttk.Frame(control_frame)
        right_btn_frame.pack(side=tk.RIGHT)
        
        self.clear_btn = ttk.Button(right_btn_frame,
                                   text="🔄 Clear All",
                                   command=self.clear_all,
                                   style="Primary.TButton")
        self.clear_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        self.organize_btn = ttk.Button(right_btn_frame,
                                      text="🚀 Organize Files",
                                      command=self.start_organizing,
                                      style="Success.TButton")
        self.organize_btn.pack(side=tk.RIGHT)
        
        # Status Bar
        status_frame = ttk.Frame(main_frame, style="Card.TFrame", padding="10")
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Status icon
        self.status_icon = tk.Label(status_frame, 
                                   text="⏳", 
                                   font=("Segoe UI", 14),
                                   bg=self.colors['light'])
        self.status_icon.pack(side=tk.LEFT, padx=(0, 10))
        
        # Status text
        status_label = ttk.Label(status_frame,
                                textvariable=self.status_var,
                                font=("Segoe UI", 10),
                                background=self.colors['light'])
        status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # File counters
        counter_frame = ttk.Frame(status_frame, background=self.colors['light'])
        counter_frame.pack(side=tk.RIGHT)
        
        ttk.Label(counter_frame, 
                 text="Found:", 
                 font=("Segoe UI", 9),
                 background=self.colors['light'],
                 foreground=self.colors['gray']).pack(side=tk.LEFT, padx=(0, 5))
        
        found_label = ttk.Label(counter_frame,
                               textvariable=self.file_count,
                               font=("Segoe UI", 10, "bold"),
                               background=self.colors['light'],
                               foreground=self.colors['secondary'])
        found_label.pack(side=tk.LEFT)
        
        ttk.Label(counter_frame, 
                 text=" | Moved:", 
                 font=("Segoe UI", 9),
                 background=self.colors['light'],
                 foreground=self.colors['gray']).pack(side=tk.LEFT, padx=(10, 5))
        
        moved_label = ttk.Label(counter_frame,
                               textvariable=self.moved_count,
                               font=("Segoe UI", 10, "bold"),
                               background=self.colors['light'],
                               foreground=self.colors['success'])
        moved_label.pack(side=tk.LEFT)
        
    def create_folder_section(self, parent, title, variable, command, hint):
        """Create a folder selection section"""
        frame = ttk.LabelFrame(parent, 
                              text=title, 
                              padding="15",
                              style="Card.TFrame")
        frame.pack(fill=tk.X, pady=(0, 10))
        
        # Input frame
        input_frame = ttk.Frame(frame, style="Card.TFrame")
        input_frame.pack(fill=tk.X)
        
        # Entry field
        entry = ttk.Entry(input_frame, 
                         textvariable=variable, 
                         font=("Segoe UI", 10))
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Browse button
        browse_btn = ttk.Button(input_frame,
                               text="Browse...",
                               command=command,
                               style="Primary.TButton")
        browse_btn.pack(side=tk.RIGHT)
        
        # Hint text
        hint_label = ttk.Label(frame,
                              text=hint,
                              font=("Segoe UI", 9),
                              foreground=self.colors['gray'],
                              background=self.colors['light'])
        hint_label.pack(anchor=tk.W, pady=(5, 0))
        
        return frame
    
    def browse_source(self):
        """Browse for source folder"""
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_folder.set(folder)
            self.scan_folder()
    
    def browse_destination(self):
        """Browse for destination folder"""
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.dest_folder.set(folder)
            self.status_var.set(f"✅ Destination folder selected: {os.path.basename(folder)}")
    
    def scan_folder(self):
        """Scan source folder for image files"""
        source = self.source_folder.get()
        
        if not source:
            messagebox.showwarning("No Folder Selected", 
                                 "Please select a source folder first!")
            return
        
        if not os.path.exists(source):
            messagebox.showerror("Folder Not Found", 
                               f"The folder does not exist:\n{source}")
            return
        
        self.status_var.set("🔍 Scanning folder for image files...")
        self.root.update()
        
        # Find image files
        image_files = []
        for ext in self.image_extensions:
            # Search for both uppercase and lowercase extensions
            image_files.extend(list(Path(source).glob(f"*{ext}")))
            image_files.extend(list(Path(source).glob(f"*{ext.upper()}")))
        
        # Remove duplicates
        image_files = list(set(image_files))
        
        # Update file count
        self.file_count.set(len(image_files))
        
        # Update preview
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete(1.0, tk.END)
        
        if image_files:
            self.preview_text.insert(tk.END, f"✅ Found {len(image_files)} image file(s):\n\n")
            self.preview_text.insert(tk.END, "="*60 + "\n")
            
            for i, file in enumerate(sorted(image_files), 1):
                file_name = file.name
                file_path = str(file)
                file_size = self.get_file_size(file_path)
                
                self.preview_text.insert(tk.END, f"{i:3d}. {file_name:<40} ({file_size})\n")
            
            self.status_var.set(f"✅ Found {len(image_files)} image file(s) ready to organize")
            self.status_icon.config(text="✅")
        else:
            self.preview_text.insert(tk.END, "❌ No image files found in this folder.\n\n")
            self.preview_text.insert(tk.END, f"Supported formats: {', '.join(self.image_extensions)}")
            self.status_var.set("❌ No image files found in the selected folder")
            self.status_icon.config(text="❌")
        
        self.preview_text.config(state=tk.DISABLED)
    
    def get_file_size(self, file_path):
        """Get human-readable file size"""
        try:
            size = os.path.getsize(file_path)
            for unit in ['B', 'KB', 'MB', 'GB']:
                if size < 1024.0:
                    return f"{size:.1f} {unit}"
                size /= 1024.0
            return f"{size:.1f} TB"
        except:
            return "Unknown size"
    
    def start_organizing(self):
        """Start the file organization process"""
        source = self.source_folder.get()
        dest = self.dest_folder.get()
        
        # Validate inputs
        if not source or not dest:
            messagebox.showwarning("Missing Information", 
                                 "Please select both source and destination folders!")
            return
        
        if not os.path.exists(source):
            messagebox.showerror("Error", "Source folder does not exist!")
            return
        
        if source == dest:
            messagebox.showerror("Error", "Source and destination cannot be the same folder!")
            return
        
        # Get image files
        image_files = []
        for ext in self.image_extensions:
            image_files.extend(list(Path(source).glob(f"*{ext}")))
            image_files.extend(list(Path(source).glob(f"*{ext.upper()}")))
        
        image_files = list(set(image_files))
        
        if not image_files:
            messagebox.showinfo("No Files", "No image files found to organize!")
            return
        
        # Confirm action
        confirm_msg = f"Organize {len(image_files)} image file(s)?\n\n"
        confirm_msg += f"From: {source}\n"
        confirm_msg += f"To: {dest}\n\n"
        confirm_msg += "Note: Files will be MOVED (not copied)."
        
        if not messagebox.askyesno("Confirm Organization", confirm_msg):
            return
        
        # Start organization in thread
        self.is_running = True
        self.moved_count.set(0)
        
        thread = threading.Thread(target=self.organize_files, 
                                 args=(image_files, dest, source))
        thread.daemon = True
        thread.start()
    
    def organize_files(self, files, destination, source_folder):
        """Organize files (run in separate thread)"""
        total_files = len(files)
        moved_files = 0
        failed_files = []
        
        # Create destination if it doesn't exist
        os.makedirs(destination, exist_ok=True)
        
        for i, file_path in enumerate(files, 1):
            if not self.is_running:
                break
            
            try:
                file_name = file_path.name
                source_file = str(file_path)
                dest_file = os.path.join(destination, file_name)
                
                # Handle duplicate files
                dest_file = self.handle_duplicate(dest_file)
                
                # Move the file
                shutil.move(source_file, dest_file)
                moved_files += 1
                
                # Update UI
                self.root.after(0, self.update_progress, i, total_files, moved_files)
                
                # Small delay for UI smoothness
                time.sleep(0.05)
                
            except Exception as e:
                failed_files.append(f"{file_name}: {str(e)}")
                print(f"Error moving {file_name}: {e}")
        
        # Show completion message
        self.root.after(0, self.show_completion, moved_files, total_files, failed_files)
    
    def handle_duplicate(self, file_path):
        """Handle duplicate file names"""
        if not os.path.exists(file_path):
            return file_path
        
        base, ext = os.path.splitext(file_path)
        counter = 1
        
        while os.path.exists(f"{base}_{counter}{ext}"):
            counter += 1
        
        return f"{base}_{counter}{ext}"
    
    def update_progress(self, current, total, moved):
        """Update progress in UI"""
        progress = (current / total) * 100
        self.moved_count.set(moved)
        
        if current < total:
            self.status_var.set(f"📤 Moving files... {current}/{total} ({progress:.0f}%)")
            self.status_icon.config(text="⏳")
        else:
            self.status_var.set(f"✅ Organization complete!")
            self.status_icon.config(text="✅")
    
    def show_completion(self, moved, total, failed):
        """Show completion message"""
        self.is_running = False
        
        if not failed:
            messagebox.showinfo("Success!", 
                              f"✅ Successfully organized {moved} of {total} file(s)!")
            self.status_var.set(f"✅ Successfully moved {moved} image file(s)")
            
            # Clear and rescan
            self.file_count.set(0)
            self.preview_text.config(state=tk.NORMAL)
            self.preview_text.delete(1.0, tk.END)
            self.preview_text.insert(tk.END, f"✅ Successfully moved {moved} file(s) to:\n")
            self.preview_text.insert(tk.END, f"{self.dest_folder.get()}\n\n")
            self.preview_text.insert(tk.END, "🔍 Select another folder to organize more files.")
            self.preview_text.config(state=tk.DISABLED)
        else:
            error_msg = f"Moved {moved} of {total} file(s).\n\n"
            error_msg += f"Failed to move {len(failed)} file(s):\n\n"
            
            for error in failed[:5]:  # Show first 5 errors
                error_msg += f"• {error}\n"
            
            if len(failed) > 5:
                error_msg += f"\n... and {len(failed)-5} more errors."
            
            messagebox.showerror("Partial Success", error_msg)
            self.status_var.set(f"⚠️ Moved {moved} of {total} files ({len(failed)} failed)")
            self.status_icon.config(text="⚠️")
    
    def clear_all(self):
        """Clear all inputs and reset"""
        self.source_folder.set("")
        self.dest_folder.set("")
        self.file_count.set(0)
        self.moved_count.set(0)
        self.status_var.set("👋 Ready to organize your image files!")
        self.status_icon.config(text="📁")
        
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete(1.0, tk.END)
        self.preview_text.insert(tk.END, "🔍 Select a source folder to see files here...\n\n")
        self.preview_text.insert(tk.END, "Supported formats: " + ", ".join(self.image_extensions))
        self.preview_text.config(state=tk.DISABLED)


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = EnhancedFileOrganizer(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()