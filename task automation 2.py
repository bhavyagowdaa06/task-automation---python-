import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import shutil
import re
import requests
import threading
from datetime import datetime

class AutomationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Automation Tool")
        self.root.geometry("900x750")
        self.root.resizable(True, True)
        
        # Center the window
        self.center_window(900, 750)
        
        # Apply modern theme
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure custom styles
        self.configure_styles()
        
        self.setup_ui()
        
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def configure_styles(self):
        # Configure colors
        colors = {
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'light': '#ecf0f1',
            'dark': '#34495e'
        }
        
        # Configure button styles
        self.style.configure('Primary.TButton',
                           background=colors['secondary'],
                           foreground='white',
                           font=('Segoe UI', 10, 'bold'),
                           padding=10,
                           borderwidth=0)
        self.style.map('Primary.TButton',
                      background=[('active', colors['dark']), ('disabled', '#95a5a6')])
        
        self.style.configure('Secondary.TButton',
                           background=colors['light'],
                           foreground=colors['primary'],
                           font=('Segoe UI', 9),
                           padding=8)
        
        # Configure label styles
        self.style.configure('Title.TLabel',
                           font=('Segoe UI', 16, 'bold'),
                           foreground=colors['primary'])
        self.style.configure('Subtitle.TLabel',
                           font=('Segoe UI', 10),
                           foreground=colors['dark'])
        self.style.configure('Section.TLabel',
                           font=('Segoe UI', 11, 'bold'),
                           foreground=colors['primary'])
        
        # Configure frame styles
        self.style.configure('Card.TFrame',
                           background='white',
                           relief='solid',
                           borderwidth=1)
        
    def setup_ui(self):
        # Main container with padding
        main_container = ttk.Frame(self.root)
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Header
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(header_frame, text="🔄 Advanced Automation Tool", 
                 style='Title.TLabel').pack(pady=(0, 5))
        ttk.Label(header_frame, text="Simplify repetitive tasks with powerful automation",
                 style='Subtitle.TLabel').pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill='both', expand=True)
        
        # Create tabs
        self.create_file_organizer_tab()
        self.create_email_extractor_tab()
        self.create_web_scraper_tab()
        
        # Status bar at bottom
        self.create_status_bar()
        
    def create_file_organizer_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='📁 File Organizer')
        
        # Main container with grid layout
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, columnspan=2, sticky='ew', pady=(0, 20))
        
        ttk.Label(title_frame, text="File & Folder Organizer", 
                 style='Section.TLabel').pack()
        ttk.Label(title_frame, text="Copy or move files and folders between locations").pack()
        
        # Left Panel - Controls
        left_panel = ttk.LabelFrame(main_frame, text="Controls", padding=15)
        left_panel.grid(row=1, column=0, sticky='nsew', padx=(0, 10))
        
        # Source section
        source_frame = ttk.Frame(left_panel)
        source_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Label(source_frame, text="Source Folder:", font=('Segoe UI', 9, 'bold')).pack(anchor='w')
        
        source_input_frame = ttk.Frame(source_frame)
        source_input_frame.pack(fill='x', pady=5)
        
        self.source_var = tk.StringVar()
        source_entry = ttk.Entry(source_input_frame, textvariable=self.source_var)
        source_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        ttk.Button(source_input_frame, text="Browse", 
                  command=self.browse_source, width=10).pack(side='left')
        
        # Destination section
        dest_frame = ttk.Frame(left_panel)
        dest_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Label(dest_frame, text="Destination Folder:", font=('Segoe UI', 9, 'bold')).pack(anchor='w')
        
        dest_input_frame = ttk.Frame(dest_frame)
        dest_input_frame.pack(fill='x', pady=5)
        
        self.dest_var = tk.StringVar()
        dest_entry = ttk.Entry(dest_input_frame, textvariable=self.dest_var)
        dest_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        ttk.Button(dest_input_frame, text="Browse", 
                  command=self.browse_destination, width=10).pack(side='left')
        
        # Operation type
        operation_frame = ttk.LabelFrame(left_panel, text="Operation", padding=10)
        operation_frame.pack(fill='x', pady=(0, 15))
        
        self.operation_var = tk.StringVar(value="copy")
        operation_inner = ttk.Frame(operation_frame)
        operation_inner.pack()
        
        ttk.Radiobutton(operation_inner, text="Copy files", 
                       variable=self.operation_var, value="copy").pack(side='left', padx=10)
        ttk.Radiobutton(operation_inner, text="Move files", 
                       variable=self.operation_var, value="move").pack(side='left', padx=10)
        
        # Options
        options_frame = ttk.LabelFrame(left_panel, text="Options", padding=10)
        options_frame.pack(fill='x', pady=(0, 15))
        
        self.recursive_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Include subdirectories", 
                       variable=self.recursive_var).pack(anchor='w', pady=2)
        
        self.preserve_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Preserve folder structure", 
                       variable=self.preserve_var).pack(anchor='w', pady=2)
        
        # File types filter
        filter_frame = ttk.Frame(options_frame)
        filter_frame.pack(fill='x', pady=10)
        
        ttk.Label(filter_frame, text="File types (comma separated):").pack(anchor='w')
        self.file_types_var = tk.StringVar()
        file_types_entry = ttk.Entry(filter_frame, textvariable=self.file_types_var)
        file_types_entry.pack(fill='x', pady=2)
        ttk.Label(filter_frame, text="Example: .jpg, .jpeg, .png, .txt", 
                 font=('Segoe UI', 8), foreground='gray').pack(anchor='w')
        
        # Action buttons
        action_frame = ttk.Frame(left_panel)
        action_frame.pack(fill='x', pady=20)
        
        ttk.Button(action_frame, text="📊 Preview", 
                  command=self.preview_files_folders, style='Secondary.TButton').pack(side='left', padx=2)
        ttk.Button(action_frame, text="▶️ Execute", 
                  command=self.execute_file_operation, style='Primary.TButton').pack(side='left', padx=2)
        ttk.Button(action_frame, text="🗑️ Clear", 
                  command=self.clear_file_log, style='Secondary.TButton').pack(side='left', padx=2)
        
        # Right Panel - Output
        right_panel = ttk.LabelFrame(main_frame, text="Output Log", padding=10)
        right_panel.grid(row=1, column=1, sticky='nsew')
        
        # Configure right panel grid
        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(0, weight=1)
        
        # Create text widget with scrollbar
        text_frame = ttk.Frame(right_panel)
        text_frame.grid(row=0, column=0, sticky='nsew')
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(text_frame)
        v_scrollbar.pack(side='right', fill='y')
        
        h_scrollbar = ttk.Scrollbar(text_frame, orient='horizontal')
        h_scrollbar.pack(side='bottom', fill='x')
        
        self.file_log = tk.Text(text_frame, 
                               height=20, 
                               width=50,
                               wrap='word',
                               font=('Consolas', 9),
                               yscrollcommand=v_scrollbar.set,
                               xscrollcommand=h_scrollbar.set)
        self.file_log.pack(side='left', fill='both', expand=True)
        
        v_scrollbar.config(command=self.file_log.yview)
        h_scrollbar.config(command=self.file_log.xview)
        
        # Statistics at bottom
        stats_frame = ttk.Frame(right_panel)
        stats_frame.grid(row=1, column=0, sticky='ew', pady=(10, 0))
        
        self.stats_label = ttk.Label(stats_frame, 
                                    text="📊 Ready to scan...", 
                                    font=('Segoe UI', 9, 'bold'))
        self.stats_label.pack(anchor='w')
        
    def create_email_extractor_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='✉️ Email Extractor')
        
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Configure grid
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, sticky='ew', pady=(0, 20))
        
        ttk.Label(title_frame, text="Email Address Extractor", 
                 style='Section.TLabel').pack()
        ttk.Label(title_frame, text="Extract email addresses from text files").pack()
        
        # Input/Output Controls
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=1, column=0, sticky='nsew')
        
        controls_frame.columnconfigure(0, weight=1)
        controls_frame.rowconfigure(2, weight=1)
        
        # Input file
        input_frame = ttk.LabelFrame(controls_frame, text="Input File", padding=15)
        input_frame.grid(row=0, column=0, sticky='ew', pady=(0, 10))
        
        ttk.Label(input_frame, text="Select text file:").pack(anchor='w')
        
        input_btn_frame = ttk.Frame(input_frame)
        input_btn_frame.pack(fill='x', pady=5)
        
        self.input_file_var = tk.StringVar()
        ttk.Entry(input_btn_frame, textvariable=self.input_file_var).pack(side='left', fill='x', expand=True, padx=(0, 5))
        ttk.Button(input_btn_frame, text="Browse", 
                  command=self.browse_input_file, width=10).pack(side='left')
        
        # Output options
        output_frame = ttk.LabelFrame(controls_frame, text="Output Options", padding=15)
        output_frame.grid(row=1, column=0, sticky='ew', pady=(0, 10))
        
        output_frame.columnconfigure(0, weight=1)
        output_frame.columnconfigure(1, weight=1)
        
        # Format selection
        format_frame = ttk.Frame(output_frame)
        format_frame.grid(row=0, column=0, sticky='w', pady=5)
        
        ttk.Label(format_frame, text="Output format:").pack(side='left', padx=(0, 10))
        self.output_format_var = tk.StringVar(value="txt")
        ttk.Radiobutton(format_frame, text="TXT", 
                       variable=self.output_format_var, value="txt").pack(side='left', padx=5)
        ttk.Radiobutton(format_frame, text="CSV", 
                       variable=self.output_format_var, value="csv").pack(side='left', padx=5)
        
        # Save location
        save_frame = ttk.Frame(output_frame)
        save_frame.grid(row=1, column=0, sticky='ew', pady=5)
        
        ttk.Label(save_frame, text="Save to:").pack(anchor='w')
        
        save_input_frame = ttk.Frame(save_frame)
        save_input_frame.pack(fill='x', pady=2)
        
        self.output_path_var = tk.StringVar(value="extracted_emails.txt")
        ttk.Entry(save_input_frame, textvariable=self.output_path_var).pack(side='left', fill='x', expand=True, padx=(0, 5))
        ttk.Button(save_input_frame, text="Browse", 
                  command=self.browse_output_file, width=10).pack(side='left')
        
        # Action buttons
        action_frame = ttk.Frame(controls_frame)
        action_frame.grid(row=2, column=0, sticky='ew', pady=20)
        
        ttk.Button(action_frame, text="🔍 Extract Emails", 
                  command=self.extract_emails, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(action_frame, text="📋 Copy All", 
                  command=self.copy_emails_to_clipboard, style='Secondary.TButton').pack(side='left', padx=5)
        
        # Results area
        results_frame = ttk.LabelFrame(main_frame, text="Extracted Results", padding=10)
        results_frame.grid(row=2, column=0, sticky='nsew', pady=(10, 0))
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Create text widget with scrollbars
        results_text_frame = ttk.Frame(results_frame)
        results_text_frame.grid(row=0, column=0, sticky='nsew')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(results_text_frame)
        v_scrollbar.pack(side='right', fill='y')
        
        h_scrollbar = ttk.Scrollbar(results_text_frame, orient='horizontal')
        h_scrollbar.pack(side='bottom', fill='x')
        
        self.email_log = tk.Text(results_text_frame,
                                height=12,
                                wrap='word',
                                font=('Consolas', 9),
                                yscrollcommand=v_scrollbar.set,
                                xscrollcommand=h_scrollbar.set)
        self.email_log.pack(side='left', fill='both', expand=True)
        
        v_scrollbar.config(command=self.email_log.yview)
        h_scrollbar.config(command=self.email_log.xview)
        
        # Stats
        self.email_stats = ttk.Label(results_frame, 
                                    text="📧 No emails extracted yet", 
                                    font=('Segoe UI', 9))
        self.email_stats.grid(row=1, column=0, sticky='w', pady=(10, 0))
        
    def create_web_scraper_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='🌐 Web Scraper')
        
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Configure grid
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, sticky='ew', pady=(0, 20))
        
        ttk.Label(title_frame, text="Web Page Scraper", 
                 style='Section.TLabel').pack()
        ttk.Label(title_frame, text="Extract content from web pages").pack()
        
        # Controls area
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=1, column=0, sticky='nsew')
        
        controls_frame.columnconfigure(0, weight=1)
        controls_frame.rowconfigure(2, weight=1)
        
        # URL input
        url_frame = ttk.LabelFrame(controls_frame, text="URL Configuration", padding=15)
        url_frame.grid(row=0, column=0, sticky='ew', pady=(0, 10))
        
        ttk.Label(url_frame, text="Webpage URL:").pack(anchor='w')
        
        url_input_frame = ttk.Frame(url_frame)
        url_input_frame.pack(fill='x', pady=5)
        
        self.url_var = tk.StringVar(value="https://www.example.com")
        url_entry = ttk.Entry(url_input_frame, textvariable=self.url_var)
        url_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        
        test_btn = ttk.Button(url_input_frame, text="Test", 
                             command=self.test_connection, width=8)
        test_btn.pack(side='left')
        
        # Save options
        save_frame = ttk.LabelFrame(controls_frame, text="Save Options", padding=15)
        save_frame.grid(row=1, column=0, sticky='ew', pady=(0, 10))
        
        ttk.Label(save_frame, text="Save as:").pack(anchor='w')
        
        save_input_frame = ttk.Frame(save_frame)
        save_input_frame.pack(fill='x', pady=5)
        
        self.save_file_var = tk.StringVar(value="scraped_content.txt")
        ttk.Entry(save_input_frame, textvariable=self.save_file_var).pack(side='left', fill='x', expand=True, padx=(0, 5))
        ttk.Button(save_input_frame, text="Browse", 
                  command=self.browse_save_file, width=10).pack(side='left')
        
        # Scraping options
        options_frame = ttk.LabelFrame(controls_frame, text="Scraping Options", padding=15)
        options_frame.grid(row=2, column=0, sticky='ew', pady=(0, 10))
        
        options_inner = ttk.Frame(options_frame)
        options_inner.pack()
        
        self.scrape_title_var = tk.BooleanVar(value=True)
        self.scrape_links_var = tk.BooleanVar(value=False)
        self.scrape_text_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(options_inner, text="Page Title", 
                       variable=self.scrape_title_var).pack(side='left', padx=10)
        ttk.Checkbutton(options_inner, text="Hyperlinks", 
                       variable=self.scrape_links_var).pack(side='left', padx=10)
        ttk.Checkbutton(options_inner, text="Main Text", 
                       variable=self.scrape_text_var).pack(side='left', padx=10)
        
        # Action button
        action_frame = ttk.Frame(controls_frame)
        action_frame.grid(row=3, column=0, sticky='ew', pady=20)
        
        ttk.Button(action_frame, text="🚀 Scrape Now", 
                  command=self.scrape_webpage, style='Primary.TButton').pack()
        
        # Results area
        results_frame = ttk.LabelFrame(main_frame, text="Scraped Content", padding=10)
        results_frame.grid(row=2, column=0, sticky='nsew', pady=(10, 0))
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Create text widget with scrollbars
        results_text_frame = ttk.Frame(results_frame)
        results_text_frame.grid(row=0, column=0, sticky='nsew')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(results_text_frame)
        v_scrollbar.pack(side='right', fill='y')
        
        h_scrollbar = ttk.Scrollbar(results_text_frame, orient='horizontal')
        h_scrollbar.pack(side='bottom', fill='x')
        
        self.result_text = tk.Text(results_text_frame,
                                  height=12,
                                  wrap='word',
                                  font=('Consolas', 9),
                                  yscrollcommand=v_scrollbar.set,
                                  xscrollcommand=h_scrollbar.set)
        self.result_text.pack(side='left', fill='both', expand=True)
        
        v_scrollbar.config(command=self.result_text.yview)
        h_scrollbar.config(command=self.result_text.xview)
        
    def create_status_bar(self):
        status_frame = ttk.Frame(self.root, relief='solid', borderwidth=1)
        status_frame.pack(side='bottom', fill='x', padx=20, pady=(0, 10))
        
        self.status_label = ttk.Label(status_frame, 
                                     text="🟢 Ready", 
                                     anchor='w',
                                     font=('Segoe UI', 9))
        self.status_label.pack(side='left', padx=10, pady=5)
        
        # Add timestamp
        self.timestamp_label = ttk.Label(status_frame,
                                        text="",
                                        anchor='e',
                                        font=('Segoe UI', 8),
                                        foreground='gray')
        self.timestamp_label.pack(side='right', padx=10, pady=5)
        self.update_timestamp()
        
    def update_timestamp(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.timestamp_label.config(text=f"Last update: {current_time}")
        self.root.after(1000, self.update_timestamp)
    
    # File Organizer Methods
    def browse_source(self):
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_var.set(folder)
            self.update_status(f"Source folder selected: {folder}")
            
    def browse_destination(self):
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.dest_var.set(folder)
            self.update_status(f"Destination folder selected: {folder}")
            
    def get_file_extensions(self):
        """Parse file extensions from input string"""
        extensions_str = self.file_types_var.get().strip()
        if not extensions_str:
            return []  # Empty list means all files
        
        extensions = []
        for ext in extensions_str.split(','):
            ext = ext.strip().lower()
            if ext:
                if not ext.startswith('.'):
                    ext = '.' + ext
                extensions.append(ext)
        
        return extensions
    
    def preview_files_folders(self):
        source = self.source_var.get()
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source folder")
            return
            
        extensions = self.get_file_extensions()
        recursive = self.recursive_var.get()
        
        self.file_log.delete(1.0, tk.END)
        self.file_log.insert(tk.END, f"{'='*60}\n")
        self.file_log.insert(tk.END, "📂 FILE PREVIEW\n")
        self.file_log.insert(tk.END, f"{'='*60}\n")
        self.file_log.insert(tk.END, f"Source: {source}\n")
        if extensions:
            self.file_log.insert(tk.END, f"Filter: {', '.join(extensions)}\n")
        self.file_log.insert(tk.END, f"Recursive: {'Yes' if recursive else 'No'}\n")
        self.file_log.insert(tk.END, f"{'-'*60}\n\n")
        
        total_files = 0
        total_folders = 0
        total_size = 0
        
        try:
            if recursive:
                for root, dirs, files in os.walk(source):
                    if root != source:
                        total_folders += 1
                    
                    for file in files:
                        file_path = os.path.join(root, file)
                        
                        if extensions:
                            file_ext = os.path.splitext(file)[1].lower()
                            if file_ext not in extensions:
                                continue
                        
                        try:
                            file_size = os.path.getsize(file_path)
                            total_size += file_size
                            total_files += 1
                            
                            rel_path = os.path.relpath(file_path, source)
                            size_str = self.format_size(file_size)
                            self.file_log.insert(tk.END, f"📄 {rel_path} ({size_str})\n")
                        except:
                            pass
            else:
                items = os.listdir(source)
                for item in items:
                    item_path = os.path.join(source, item)
                    
                    if os.path.isdir(item_path):
                        total_folders += 1
                        self.file_log.insert(tk.END, f"📁 {item}/\n")
                    elif os.path.isfile(item_path):
                        if extensions:
                            file_ext = os.path.splitext(item)[1].lower()
                            if file_ext not in extensions:
                                continue
                        
                        try:
                            file_size = os.path.getsize(item_path)
                            total_size += file_size
                            total_files += 1
                            size_str = self.format_size(file_size)
                            self.file_log.insert(tk.END, f"📄 {item} ({size_str})\n")
                        except:
                            pass
                    
        except Exception as e:
            self.file_log.insert(tk.END, f"\n❌ Error: {str(e)}\n")
            
        self.file_log.insert(tk.END, f"\n{'='*60}\n")
        self.file_log.insert(tk.END, "📊 PREVIEW COMPLETE\n")
        self.file_log.insert(tk.END, f"{'='*60}\n")
        
        # Update statistics
        size_str = self.format_size(total_size)
        self.stats_label.config(
            text=f"📁 Folders: {total_folders} | 📄 Files: {total_files} | 💾 Size: {size_str}"
        )
        
        self.update_status(f"Found {total_files} files and {total_folders} folders")
        
    def execute_file_operation(self):
        source = self.source_var.get()
        dest = self.dest_var.get()
        
        if not source or not os.path.exists(source):
            messagebox.showerror("Error", "Please select a valid source folder")
            return
            
        if not dest:
            messagebox.showerror("Error", "Please select a destination folder")
            return
            
        operation = self.operation_var.get()
        extensions = self.get_file_extensions()
        recursive = self.recursive_var.get()
        preserve = self.preserve_var.get()
        
        # Confirm operation
        if not messagebox.askyesno("Confirm", 
                                  f"Are you sure you want to {operation} files?\n\n"
                                  f"Source: {source}\n"
                                  f"Destination: {dest}"):
            return
            
        self.file_log.insert(tk.END, f"\n{'='*60}\n")
        self.file_log.insert(tk.END, f"🚀 Starting {operation.upper()} operation...\n")
        self.file_log.insert(tk.END, f"{'='*60}\n\n")
        
        copied_files = 0
        copied_folders = 0
        errors = 0
        
        try:
            if not os.path.exists(dest):
                os.makedirs(dest)
                
            if recursive:
                for root, dirs, files in os.walk(source):
                    if preserve:
                        rel_root = os.path.relpath(root, source)
                        dest_root = os.path.join(dest, rel_root)
                        if not os.path.exists(dest_root):
                            os.makedirs(dest_root)
                            if root != source:
                                copied_folders += 1
                    else:
                        dest_root = dest
                    
                    for file in files:
                        src_path = os.path.join(root, file)
                        
                        if extensions:
                            file_ext = os.path.splitext(file)[1].lower()
                            if file_ext not in extensions:
                                continue
                        
                        dest_path = os.path.join(dest_root, file)
                        
                        try:
                            if operation == "copy":
                                shutil.copy2(src_path, dest_path)
                                self.file_log.insert(tk.END, f"✅ Copied: {file}\n")
                            else:
                                shutil.move(src_path, dest_path)
                                self.file_log.insert(tk.END, f"🚚 Moved: {file}\n")
                            copied_files += 1
                        except Exception as e:
                            self.file_log.insert(tk.END, f"❌ Failed: {file} - {str(e)}\n")
                            errors += 1
            else:
                items = os.listdir(source)
                for item in items:
                    src_path = os.path.join(source, item)
                    dest_path = os.path.join(dest, item)
                    
                    if os.path.isdir(src_path):
                        try:
                            if operation == "copy":
                                shutil.copytree(src_path, dest_path)
                                self.file_log.insert(tk.END, f"✅ Copied folder: {item}/\n")
                            else:
                                shutil.move(src_path, dest_path)
                                self.file_log.insert(tk.END, f"🚚 Moved folder: {item}/\n")
                            copied_folders += 1
                        except Exception as e:
                            self.file_log.insert(tk.END, f"❌ Failed folder: {item} - {str(e)}\n")
                            errors += 1
                    elif os.path.isfile(src_path):
                        if extensions:
                            file_ext = os.path.splitext(item)[1].lower()
                            if file_ext not in extensions:
                                continue
                        
                        try:
                            if operation == "copy":
                                shutil.copy2(src_path, dest_path)
                                self.file_log.insert(tk.END, f"✅ Copied: {item}\n")
                            else:
                                shutil.move(src_path, dest_path)
                                self.file_log.insert(tk.END, f"🚚 Moved: {item}\n")
                            copied_files += 1
                        except Exception as e:
                            self.file_log.insert(tk.END, f"❌ Failed: {item} - {str(e)}\n")
                            errors += 1
            
            self.file_log.insert(tk.END, f"\n{'='*60}\n")
            self.file_log.insert(tk.END, "✅ OPERATION COMPLETE\n")
            self.file_log.insert(tk.END, f"{'='*60}\n")
            self.file_log.insert(tk.END, f"📄 Files processed: {copied_files}\n")
            self.file_log.insert(tk.END, f"📁 Folders processed: {copied_folders}\n")
            if errors > 0:
                self.file_log.insert(tk.END, f"⚠️  Errors encountered: {errors}\n")
                
            messagebox.showinfo("Success", 
                              f"Operation completed!\n\n"
                              f"Files: {copied_files}\n"
                              f"Folders: {copied_folders}\n"
                              f"Errors: {errors}")
            self.update_status(f"{operation.capitalize()}ed {copied_files} files and {copied_folders} folders")
            
        except Exception as e:
            self.file_log.insert(tk.END, f"\n❌ Operation failed: {str(e)}\n")
            messagebox.showerror("Error", f"Operation failed: {str(e)}")
            
    def clear_file_log(self):
        self.file_log.delete(1.0, tk.END)
        self.stats_label.config(text="📊 Ready to scan...")
        self.update_status("Log cleared")
        
    # Email Extractor Methods
    def browse_input_file(self):
        filename = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.input_file_var.set(filename)
            self.update_status(f"Input file selected: {os.path.basename(filename)}")
            
    def browse_output_file(self):
        filename = filedialog.asksaveasfilename(
            title="Save Output File",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.output_path_var.set(filename)
            self.update_status(f"Output file set: {os.path.basename(filename)}")
            
    def extract_emails(self):
        input_file = self.input_file_var.get()
        
        if not input_file or not os.path.exists(input_file):
            messagebox.showerror("Error", "Please select a valid input file")
            return
            
        try:
            # Read input file
            try:
                with open(input_file, 'r', encoding='utf-8') as f:
                    content = f.read()
            except UnicodeDecodeError:
                with open(input_file, 'r', encoding='latin-1') as f:
                    content = f.read()
                    
            # Extract emails
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'
            emails = re.findall(email_pattern, content)
            
            # Remove duplicates
            unique_emails = []
            seen = set()
            for email in emails:
                email_lower = email.lower()
                if email_lower not in seen:
                    seen.add(email_lower)
                    unique_emails.append(email)
            
            # Display results
            self.email_log.delete(1.0, tk.END)
            self.email_log.insert(tk.END, f"{'='*60}\n")
            self.email_log.insert(tk.END, "📧 EXTRACTED EMAILS\n")
            self.email_log.insert(tk.END, f"{'='*60}\n")
            self.email_log.insert(tk.END, f"Source: {os.path.basename(input_file)}\n")
            self.email_log.insert(tk.END, f"Total found: {len(emails)}\n")
            self.email_log.insert(tk.END, f"Unique emails: {len(unique_emails)}\n")
            self.email_log.insert(tk.END, f"{'-'*60}\n\n")
            
            if unique_emails:
                for i, email in enumerate(unique_emails, 1):
                    self.email_log.insert(tk.END, f"{i:3}. {email}\n")
            else:
                self.email_log.insert(tk.END, "No email addresses found.\n")
                
            # Update stats
            self.email_stats.config(
                text=f"📧 Found: {len(emails)} emails | Unique: {len(unique_emails)}"
            )
            
            # Save to file
            if unique_emails:
                output_file = self.output_path_var.get()
                if not output_file:
                    output_file = "extracted_emails.txt"
                    
                output_format = self.output_format_var.get()
                if not output_file.endswith(('.txt', '.csv')):
                    output_file += f".{output_format}"
                    
                try:
                    if output_format == "csv":
                        with open(output_file, 'w', encoding='utf-8') as f:
                            f.write("No.,Email Address\n")
                            for i, email in enumerate(unique_emails, 1):
                                f.write(f"{i},{email}\n")
                    else:
                        with open(output_file, 'w', encoding='utf-8') as f:
                            f.write("Extracted Email Addresses\n")
                            f.write("="*40 + "\n")
                            f.write(f"Source: {input_file}\n")
                            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                            f.write(f"Total emails found: {len(emails)}\n")
                            f.write(f"Unique emails: {len(unique_emails)}\n")
                            f.write("="*40 + "\n\n")
                            for email in unique_emails:
                                f.write(f"{email}\n")
                    
                    self.email_log.insert(tk.END, f"\n{'='*60}\n")
                    self.email_log.insert(tk.END, f"✅ Saved to: {output_file}\n")
                    self.update_status(f"Extracted {len(unique_emails)} emails to {os.path.basename(output_file)}")
                    
                except Exception as e:
                    self.email_log.insert(tk.END, f"\n❌ Failed to save: {str(e)}\n")
            else:
                self.update_status("No emails found in the file")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to extract emails: {str(e)}")
            
    def copy_emails_to_clipboard(self):
        try:
            content = self.email_log.get("1.0", "end-1c")
            if content.strip():
                self.root.clipboard_clear()
                self.root.clipboard_append(content)
                self.update_status("Emails copied to clipboard")
                messagebox.showinfo("Success", "Email list copied to clipboard!")
        except:
            messagebox.showerror("Error", "Failed to copy to clipboard")
            
    # Web Scraper Methods
    def browse_save_file(self):
        filename = filedialog.asksaveasfilename(
            title="Save Scraped Content",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.save_file_var.set(filename)
            self.update_status(f"Save file set: {os.path.basename(filename)}")
            
    def test_connection(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "Testing connection...\n")
        
        threading.Thread(target=self._test_connection_thread, args=(url,), daemon=True).start()
        
    def _test_connection_thread(self, url):
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            self.root.after(0, self._display_connection_result, True, f"✅ Connection successful! Status: {response.status_code}")
        except Exception as e:
            self.root.after(0, self._display_connection_result, False, f"❌ Connection failed: {str(e)}")
            
    def _display_connection_result(self, success, message):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, message + "\n")
        self.update_status("Connection test completed")
        
    def scrape_webpage(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        save_file = self.save_file_var.get()
        if not save_file:
            messagebox.showerror("Error", "Please specify a save file")
            return
            
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "🌐 Fetching webpage...\n")
        self.update_status(f"Scraping {url}")
        
        threading.Thread(target=self._scrape_webpage_thread, args=(url, save_file), daemon=True).start()
        
    def _scrape_webpage_thread(self, url, save_file):
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            content = response.text
            
            # Extract information
            results = []
            results.append("="*60)
            results.append("🌐 SCRAPED CONTENT")
            results.append("="*60)
            results.append(f"URL: {url}")
            results.append(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            results.append(f"Status: {response.status_code}")
            results.append("-"*60)
            
            if self.scrape_title_var.get():
                title_match = re.search(r'<title>(.*?)</title>', content, re.IGNORECASE | re.DOTALL)
                if title_match:
                    title = title_match.group(1).strip()
                    results.append(f"Title: {title}")
                else:
                    results.append("Title: Not found")
                    
            if self.scrape_links_var.get():
                links = re.findall(r'href=["\'](https?://[^"\']+)["\']', content)
                if links:
                    results.append("\n🔗 Hyperlinks:")
                    for i, link in enumerate(set(links)[:15], 1):
                        results.append(f"{i:2}. {link}")
                    
            if self.scrape_text_var.get():
                # Extract text content
                cleaned = re.sub(r'<script.*?</script>', '', content, flags=re.DOTALL)
                cleaned = re.sub(r'<style.*?</style>', '', cleaned, flags=re.DOTALL)
                text_matches = re.findall(r'>([^<]+)<', cleaned)
                main_text = ' '.join([t.strip() for t in text_matches if t.strip()])
                
                if main_text:
                    results.append("\n📝 Main Text:")
                    preview = main_text[:500] + ("..." if len(main_text) > 500 else "")
                    results.append(preview)
                    
            # Save to file
            try:
                with open(save_file, 'w', encoding='utf-8') as f:
                    for line in results:
                        f.write(line + '\n')
                        
                self.root.after(0, self._display_scrape_result, True, results, save_file)
            except Exception as e:
                self.root.after(0, self._display_scrape_result, False, results, str(e))
                
        except Exception as e:
            self.root.after(0, self._display_scrape_error, f"Failed to scrape: {str(e)}")
            
    def _display_scrape_result(self, success, results, save_info):
        self.result_text.delete(1.0, tk.END)
        
        for line in results:
            self.result_text.insert(tk.END, line + '\n')
            
        self.result_text.insert(tk.END, "\n" + "="*60 + "\n")
        
        if success:
            self.result_text.insert(tk.END, f"✅ Saved to: {save_info}\n")
            self.update_status(f"Content saved to {os.path.basename(save_info)}")
        else:
            self.result_text.insert(tk.END, f"❌ Save failed: {save_info}\n")
            self.update_status("Failed to save content")
            
    def _display_scrape_error(self, error_msg):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"❌ {error_msg}\n")
        self.update_status("Web scraping failed")
        
    # Utility Methods
    def format_size(self, size_bytes):
        """Convert file size to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} PB"
        
    def update_status(self, message):
        self.status_label.config(text=f"🟢 {message}")

def main():
    root = tk.Tk()
    app = AutomationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()