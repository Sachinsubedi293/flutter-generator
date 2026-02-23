"""
Flutter Clean Architecture Generator
Modern GUI tool for generating clean architecture structure for Flutter projects
Author: Generated Tool
Date: November 30, 2025
"""

__version__ = "1.0.0"

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import json
import os
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import yaml

# Import custom modules
from generators.entity_generator import EntityGenerator
from generators.model_generator import ModelGenerator
from generators.repository_generator import RepositoryGenerator
from generators.usecase_generator import UseCaseGenerator
from generators.provider_generator import ProviderGenerator
from generators.datasource_generator import DataSourceGenerator
from generators.pagination_generator import PaginationGenerator
from generators.dio_generator import DioGenerator
from generators.common_models_generator import CommonModelsGenerator
from generators.common_widgets_generator import CommonWidgetsGenerator
from generators.test_generator import TestGenerator
from utils.file_utils import FileUtils
from utils.config_manager import ConfigManager
from ui.modern_theme import ModernTheme


class FlutterCleanArchGenerator:
    """Main application class for Flutter Clean Architecture Generator"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"Flutter Clean Architecture Generator v{__version__}")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Initialize managers
        self.config_manager = ConfigManager()
        self.file_utils = FileUtils()
        
        # Apply modern theme
        self.theme = ModernTheme(root)
        self.theme.apply()
        
        # Variables
        self.base_path_var = tk.StringVar(value=self.config_manager.get_last_path())
        self.feature_name_var = tk.StringVar()
        self.use_freezed_var = tk.BooleanVar(value=True)
        self.use_dartz_var = tk.BooleanVar(value=True)
        self.use_riverpod_var = tk.BooleanVar(value=True)
        self.generate_tests_var = tk.BooleanVar(value=False)
        self.use_retrofit_var = tk.BooleanVar(value=False)
        self.use_hive_var = tk.BooleanVar(value=True)
        
        # New variables for enhanced features
        self.requires_auth_var = tk.BooleanVar(value=True)
        self.existing_dio_provider_var = tk.StringVar(value="")
        self.use_pagination_var = tk.BooleanVar(value=False)
        self.pagination_type_var = tk.StringVar(value="offset")
        
        # Variables for common generators
        self.generate_dio_config_var = tk.BooleanVar(value=False)
        self.generate_common_models_var = tk.BooleanVar(value=False)
        self.generate_common_widgets_var = tk.BooleanVar(value=False)
        
        # Field storage
        self.entity_fields: List[Tuple[str, str, bool]] = []  # (type, name, nullable)
        # Sub-class fields detected from multi-class schema paste
        # dict: {ClassName: [(type, name, nullable), ...]}
        self.sub_classes: Dict[str, List[Tuple[str, str, bool]]] = {}
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the main UI layout"""
        # Create main container with padding
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Configure grid weights
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(1, weight=1)
        
        # Header
        self.create_header(main_container)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        # Create tabs
        self.create_basic_tab()
        self.create_entity_tab()
        self.create_options_tab()
        self.create_preview_tab()

        # Bind tab-change to wizard navigation
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)
        
        # Bottom navigation bar
        self.create_bottom_buttons(main_container)
        
    def create_header(self, parent):
        """Create header section"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Title
        title_label = ttk.Label(
            header_frame,
            text="🚀 Flutter Clean Architecture Generator",
            font=("Segoe UI", 18, "bold")
        )
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        # Subtitle
        subtitle_label = ttk.Label(
            header_frame,
            text="Generate complete feature structure with entity, model, repository, usecase, and provider",
            font=("Segoe UI", 10)
        )
        subtitle_label.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
    def create_basic_tab(self):
        """Create basic configuration tab"""
        basic_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(basic_frame, text="📁 Basic Setup")
        
        # Base path section
        path_frame = ttk.LabelFrame(basic_frame, text="Project Location", padding="15")
        path_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        basic_frame.columnconfigure(0, weight=1)
        
        ttk.Label(path_frame, text="Base Path:").grid(row=0, column=0, sticky=tk.W)
        path_entry = ttk.Entry(path_frame, textvariable=self.base_path_var, width=60)
        path_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        
        btn_frame = ttk.Frame(path_frame)
        btn_frame.grid(row=1, column=1, padx=(10, 0))
        
        ttk.Button(btn_frame, text="📂 Browse", command=self.choose_base_path).pack(side=tk.LEFT)
        ttk.Button(btn_frame, text="🔍 Detect", command=self.auto_detect_project).pack(side=tk.LEFT, padx=(5, 0))
        
        path_frame.columnconfigure(0, weight=1)
        
        # Feature name section
        feature_frame = ttk.LabelFrame(basic_frame, text="Feature Information", padding="15")
        feature_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Label(feature_frame, text="Feature Name (snake_case):").grid(row=0, column=0, sticky=tk.W)
        feature_entry = ttk.Entry(feature_frame, textvariable=self.feature_name_var, width=60)
        feature_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        
        hint_label = ttk.Label(
            feature_frame,
            text="💡 Examples: user_profile, product_catalog, order_management",
            font=("Segoe UI", 9, "italic")
        )
        hint_label.grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        
        feature_frame.columnconfigure(0, weight=1)
        
        # Quick templates
        template_frame = ttk.LabelFrame(basic_frame, text="Quick Templates", padding="15")
        template_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        ttk.Label(template_frame, text="Load a predefined template:").grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        templates = [
            ("User Authentication", self.load_auth_template),
            ("Product Catalog", self.load_product_template),
            ("Blog Post", self.load_blog_template),
            ("Order Management", self.load_order_template),
        ]
        
        btn_container = ttk.Frame(template_frame)
        btn_container.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        for idx, (name, command) in enumerate(templates):
            ttk.Button(btn_container, text=name, command=command).grid(
                row=0, column=idx, padx=(0, 10), sticky=tk.W
            )
        
    def create_entity_tab(self):
        """Create entity/model definition tab"""
        entity_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(entity_frame, text="🏗️ Entity & Fields")
        
        # Configure grid
        entity_frame.columnconfigure(0, weight=1)
        entity_frame.rowconfigure(1, weight=1)
        
        # Instructions
        instruction_frame = ttk.Frame(entity_frame)
        instruction_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Label(
            instruction_frame,
            text="Define your entity fields below. You can add them manually or paste entity/model code.",
            font=("Segoe UI", 10)
        ).pack(anchor=tk.W)
        
        # Two column layout
        paned = ttk.PanedWindow(entity_frame, orient=tk.HORIZONTAL)
        paned.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # ── Left panel — wrapped in a Canvas so it is always scrollable ──
        left_outer = ttk.Frame(paned)
        paned.add(left_outer, weight=1)

        _lc = tk.Canvas(left_outer, highlightthickness=0)
        _lvsb = ttk.Scrollbar(left_outer, orient=tk.VERTICAL, command=_lc.yview)
        _lvsb.pack(side=tk.RIGHT, fill=tk.Y)
        _lc.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        _lc.configure(yscrollcommand=_lvsb.set)

        left_frame = ttk.Frame(_lc, padding=(0, 0, 4, 0))
        _lwin = _lc.create_window((0, 0), window=left_frame, anchor="nw")

        def _lc_configure(e, c=_lc): c.configure(scrollregion=c.bbox("all"))
        def _lc_width(e, c=_lc, w=_lwin): c.itemconfig(w, width=e.width)
        def _lc_scroll(e, c=_lc): c.yview_scroll(int(-1 * (e.delta / 120)), "units")

        left_frame.bind("<Configure>", _lc_configure)
        _lc.bind("<Configure>", _lc_width)
        _lc.bind("<Enter>", lambda e, c=_lc, f=_lc_scroll: c.bind_all("<MouseWheel>", f))
        _lc.bind("<Leave>", lambda e, c=_lc: c.unbind_all("<MouseWheel>"))
        
        # Field list
        fields_frame = ttk.LabelFrame(left_frame, text="Entity Fields", padding="10")
        fields_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Field table with scrollbars
        list_container = ttk.Frame(fields_frame)
        list_container.pack(fill=tk.BOTH, expand=True)

        v_scrollbar = ttk.Scrollbar(list_container, orient=tk.VERTICAL)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar = ttk.Scrollbar(list_container, orient=tk.HORIZONTAL)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)

        self.fields_tree = ttk.Treeview(
            list_container,
            columns=("type", "name", "nullable"),
            show="headings",
            height=10,
            selectmode=tk.BROWSE,
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set,
        )
        self.fields_tree.heading("type",     text="Type")
        self.fields_tree.heading("name",     text="Field Name")
        self.fields_tree.heading("nullable", text="Null?")
        self.fields_tree.column("type",     width=150, stretch=True)
        self.fields_tree.column("name",     width=160, stretch=True)
        self.fields_tree.column("nullable", width=55,  stretch=False, anchor=tk.CENTER)
        self.fields_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.config(command=self.fields_tree.yview)
        h_scrollbar.config(command=self.fields_tree.xview)
        self.fields_tree.tag_configure("nullable_yes", foreground="#9CA3AF")
        self.fields_tree.tag_configure("nullable_no",  foreground="#374151")

        # Bind double-click to edit field
        self.fields_tree.bind('<Double-Button-1>', self.edit_selected_field)
        self.fields_tree.bind('<Return>',          self.edit_selected_field)
        
        # Add field section
        add_field_frame = ttk.LabelFrame(left_frame, text="Add New Field", padding="10")
        add_field_frame.pack(fill=tk.X)
        
        # Field type
        ttk.Label(add_field_frame, text="Type:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.field_type_var = tk.StringVar(value="String")
        self.field_type_combo = ttk.Combobox(
            add_field_frame,
            textvariable=self.field_type_var,
            values=["String", "int", "double", "bool", "DateTime", "List<String>", "List<int>", "Map<String, dynamic>", "Custom"],
            width=20
        )
        self.field_type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        # Field name
        ttk.Label(add_field_frame, text="Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.field_name_var = tk.StringVar()
        name_entry = ttk.Entry(add_field_frame, textvariable=self.field_name_var, width=20)
        name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        # Nullable checkbox
        self.field_nullable_var = tk.BooleanVar(value=False)
        nullable_check = ttk.Checkbutton(
            add_field_frame,
            text="Nullable (?)",
            variable=self.field_nullable_var
        )
        nullable_check.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        add_field_frame.columnconfigure(1, weight=1)
        
        # Buttons
        btn_frame = ttk.Frame(add_field_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Button(btn_frame, text="➕ Add Field", command=self.add_field).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="✏️ Edit", command=self.edit_selected_field).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="🗑️ Remove", command=self.remove_field).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="🔄 Clear All", command=self.clear_fields).pack(side=tk.LEFT, padx=2)

        # ── Sub-classes panel ──────────────────────────────────────────────
        sub_frame = ttk.LabelFrame(
            left_frame,
            text="📦 Detected Sub-Classes  (each gets its own entity + model files)",
            padding="10"
        )
        sub_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        sub_tree_container = ttk.Frame(sub_frame)
        sub_tree_container.pack(fill=tk.BOTH, expand=True)

        sub_tree_vsb = ttk.Scrollbar(sub_tree_container, orient=tk.VERTICAL)
        sub_tree_vsb.pack(side=tk.RIGHT, fill=tk.Y)

        self.sub_classes_tree = ttk.Treeview(
            sub_tree_container,
            columns=("type", "nullable"),
            show="tree headings",
            selectmode="browse",
            height=6,
            yscrollcommand=sub_tree_vsb.set,
        )
        self.sub_classes_tree.heading("#0", text="Class / Field")
        self.sub_classes_tree.heading("type",     text="Type")
        self.sub_classes_tree.heading("nullable", text="Nullable")
        self.sub_classes_tree.column("#0",       width=160, stretch=True)
        self.sub_classes_tree.column("type",     width=110, stretch=True)
        self.sub_classes_tree.column("nullable", width=60,  stretch=False)
        self.sub_classes_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sub_tree_vsb.config(command=self.sub_classes_tree.yview)

        # Sub-class management buttons
        sub_btns = ttk.Frame(sub_frame)
        sub_btns.pack(fill=tk.X, pady=(6, 0))
        ttk.Button(sub_btns, text="➕ Add Sub-Class",    command=self.add_sub_class_dialog).pack(side=tk.LEFT, padx=2)
        ttk.Button(sub_btns, text="✏️ Edit Sub-Class",   command=self.edit_sub_class_dialog).pack(side=tk.LEFT, padx=2)
        ttk.Button(sub_btns, text="🗑️ Remove Sub-Class", command=self.remove_sub_class).pack(side=tk.LEFT, padx=2)

        # Placeholder row when empty
        self.sub_classes_tree.insert(
            "", tk.END,
            text="  (none detected yet — paste a multi-class schema and click Parse)",
            values=("", ""),
            tags=("placeholder",),
        )
        self.sub_classes_tree.tag_configure("placeholder", foreground="#9CA3AF")
        self.sub_classes_tree.tag_configure("class_row",   foreground="#4F46E5", font=("Segoe UI", 9, "bold"))
        self.sub_classes_tree.tag_configure("field_row",   foreground="#374151")

        # Right: Code parser
        right_frame = ttk.Frame(paned)
        paned.add(right_frame, weight=1)
        
        parser_frame = ttk.LabelFrame(right_frame, text="Parse from Code", padding="10")
        parser_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(
            parser_frame,
            text="Paste Dart class code  or  raw JSON  \u2014 both are supported:",
            font=("Segoe UI", 10)
        ).pack(anchor=tk.W, pady=(0, 5))
        
        self.code_input = scrolledtext.ScrolledText(
            parser_frame,
            wrap=tk.NONE,
            width=40,
            height=18,
            font=("Consolas", 11),
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#E5E7EB",
            highlightcolor="#6366F1"
        )
        self.code_input.pack(fill=tk.BOTH, expand=True)
        
        # Parse button
        parse_btn_frame = ttk.Frame(parser_frame)
        parse_btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(
            parse_btn_frame,
            text="🔍 Parse Fields",
            command=self.parse_entity_code
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            parse_btn_frame,
            text="📋 Load Example",
            command=self.load_example_code
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            parse_btn_frame,
            text="{ } JSON Example",
            command=self.load_json_example
        ).pack(side=tk.LEFT, padx=2)

        # Status label showing detected classes
        self.parse_status_var = tk.StringVar(value="")
        self.parse_status_label = ttk.Label(
            parser_frame,
            textvariable=self.parse_status_var,
            font=("Segoe UI", 9, "italic"),
            foreground="#6366F1",
            wraplength=320,
            justify=tk.LEFT,
        )
        self.parse_status_label.pack(anchor=tk.W, pady=(6, 0))
        
    def create_options_tab(self):
        """Create options and configuration tab with scrolling"""
        # Main container for the tab
        tab_frame = ttk.Frame(self.notebook)
        self.notebook.add(tab_frame, text="⚙️ Options")
        
        # Create canvas and scrollbar for scrolling
        canvas = tk.Canvas(tab_frame, highlightthickness=0, bg="#F9FAFB")
        scrollbar = ttk.Scrollbar(tab_frame, orient=tk.VERTICAL, command=canvas.yview)
        
        # Scrollable frame inside canvas
        options_frame = ttk.Frame(canvas, padding="20")
        
        # Configure canvas scrolling
        def configure_scroll(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
        options_frame.bind("<Configure>", configure_scroll)
        
        # Create window in canvas
        canvas_window = canvas.create_window((0, 0), window=options_frame, anchor="nw")
        
        # Make the frame expand to canvas width
        def configure_canvas_width(event):
            canvas.itemconfig(canvas_window, width=event.width)
        
        canvas.bind("<Configure>", configure_canvas_width)
        
        # Bind mousewheel to canvas
        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))
        
        # Pack scrollbar and canvas
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Package options
        package_frame = ttk.LabelFrame(options_frame, text="Package Dependencies", padding="15")
        package_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        options_frame.columnconfigure(0, weight=1)
        
        ttk.Checkbutton(
            package_frame,
            text="✨ Use Freezed (Immutable classes)",
            variable=self.use_freezed_var
        ).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            package_frame,
            text="🎯 Use Dartz (Functional programming)",
            variable=self.use_dartz_var
        ).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            package_frame,
            text="🔄 Use Riverpod (State management)",
            variable=self.use_riverpod_var
        ).grid(row=2, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            package_frame,
            text="🌐 Use Retrofit (API client)",
            variable=self.use_retrofit_var
        ).grid(row=3, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            package_frame,
            text="💾 Use Hive (Local storage)",
            variable=self.use_hive_var
        ).grid(row=4, column=0, sticky=tk.W, pady=5)
        
        # API Configuration options
        api_frame = ttk.LabelFrame(options_frame, text="API Configuration", padding="15")
        api_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Checkbutton(
            api_frame,
            text="🔐 Requires Authentication (Token/Bearer)",
            variable=self.requires_auth_var
        ).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        ttk.Label(api_frame, text="Existing Dio Provider Name (leave empty to generate new):").grid(
            row=1, column=0, sticky=tk.W, pady=5
        )
        ttk.Entry(
            api_frame,
            textvariable=self.existing_dio_provider_var,
            width=30
        ).grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        hint_label = ttk.Label(
            api_frame,
            text="💡 e.g., authenticatedDioProvider, publicDioProvider",
            font=("Segoe UI", 8, "italic")
        )
        hint_label.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        
        # Pagination options
        pagination_frame = ttk.LabelFrame(options_frame, text="Pagination Options", padding="15")
        pagination_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Checkbutton(
            pagination_frame,
            text="📄 Enable Pagination Support",
            variable=self.use_pagination_var
        ).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        ttk.Label(pagination_frame, text="Pagination Type:").grid(row=1, column=0, sticky=tk.W, pady=5)
        pagination_combo = ttk.Combobox(
            pagination_frame,
            textvariable=self.pagination_type_var,
            values=["offset", "cursor", "page"],
            width=20,
            state="readonly"
        )
        pagination_combo.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        pagination_hint = ttk.Label(
            pagination_frame,
            text="💡 offset: limit/offset | cursor: next_cursor | page: page/pageSize",
            font=("Segoe UI", 8, "italic")
        )
        pagination_hint.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        
        # Common Templates options
        common_frame = ttk.LabelFrame(options_frame, text="Common Templates (Core folder)", padding="15")
        common_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Checkbutton(
            common_frame,
            text="🌐 Generate Dio Configuration (Interceptors, Auth, Cache, Retry)",
            variable=self.generate_dio_config_var
        ).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            common_frame,
            text="📦 Generate Common Models (Result, ApiError, NetworkInfo, etc.)",
            variable=self.generate_common_models_var
        ).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        ttk.Checkbutton(
            common_frame,
            text="🎨 Generate Common Widgets (AsyncValue, Empty, Loading, Shimmer)",
            variable=self.generate_common_widgets_var
        ).grid(row=2, column=0, sticky=tk.W, pady=5)
        
        common_hint = ttk.Label(
            common_frame,
            text="💡 These files will be generated in lib/core/ folder (shared across features)",
            font=("Segoe UI", 8, "italic")
        )
        common_hint.grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        
        # Generation options
        gen_frame = ttk.LabelFrame(options_frame, text="Generation Options", padding="15")
        gen_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Checkbutton(
            gen_frame,
            text="🧪 Generate Unit Tests",
            variable=self.generate_tests_var
        ).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        # File structure preview
        structure_frame = ttk.LabelFrame(options_frame, text="File Structure Preview", padding="15")
        structure_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        options_frame.rowconfigure(5, weight=1)
        
        structure_text = scrolledtext.ScrolledText(
            structure_frame,
            wrap=tk.NONE,
            width=60,
            height=14,
            font=("Consolas", 11),
            state=tk.DISABLED,
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#E5E7EB"
        )
        structure_text.pack(fill=tk.BOTH, expand=True)
        self.structure_text = structure_text

        # Give the structure text its own mousewheel so the outer canvas
        # scroll does not steal the event when hovering here.
        def _st_scroll(e, w=structure_text):
            w.yview_scroll(int(-1 * (e.delta / 120)), "units")
            return "break"
        structure_text.bind("<MouseWheel>", _st_scroll)
        structure_text.bind("<Enter>", lambda e, c=canvas: c.unbind_all("<MouseWheel>"))
        structure_text.bind("<Leave>", lambda e, c=canvas, f=on_mousewheel: c.bind_all("<MouseWheel>", f))

        ttk.Button(
            structure_frame,
            text="🔄 Update Preview",
            command=self.update_structure_preview
        ).pack(pady=(10, 0))
        
    def create_preview_tab(self):
        """Create code preview tab — file tree on the left, code on the right."""
        preview_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(preview_frame, text="👁️ Preview")

        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)

        # ── Top bar ─────────────────────────────────────────────────────────
        top_bar = ttk.Frame(preview_frame)
        top_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 6))

        ttk.Label(
            top_bar,
            text="Click any  .dart  file in the tree to preview its generated code.",
            font=("Segoe UI", 9, "italic"),
            foreground="#6B7280",
        ).pack(side=tk.LEFT)

        ttk.Button(
            top_bar, text="🔄 Refresh",
            command=self.update_preview
        ).pack(side=tk.RIGHT)

        # ── Horizontal split: file tree  |  code viewer ──────────────────
        split = ttk.PanedWindow(preview_frame, orient=tk.HORIZONTAL)
        split.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # ── Left: file tree ───────────────────────────────────────────────
        tree_frame = ttk.LabelFrame(split, text="📂 Files to generate", padding="6")
        split.add(tree_frame, weight=1)

        tree_vsb = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        tree_vsb.pack(side=tk.RIGHT, fill=tk.Y)
        tree_hsb = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_hsb.pack(side=tk.BOTTOM, fill=tk.X)

        self.preview_file_tree = ttk.Treeview(
            tree_frame,
            show="tree",
            selectmode="browse",
            yscrollcommand=tree_vsb.set,
            xscrollcommand=tree_hsb.set,
        )
        self.preview_file_tree.pack(fill=tk.BOTH, expand=True)
        tree_vsb.config(command=self.preview_file_tree.yview)
        tree_hsb.config(command=self.preview_file_tree.xview)
        self.preview_file_tree.column("#0", width=240, stretch=True)
        self.preview_file_tree.tag_configure("folder",    foreground="#4F46E5", font=("Segoe UI", 9, "bold"))
        self.preview_file_tree.tag_configure("dart_file", foreground="#0F766E", font=("Consolas", 10))
        self.preview_file_tree.tag_configure("gen_file",  foreground="#9CA3AF", font=("Consolas", 9))
        self.preview_file_tree.tag_configure("selected",  foreground="#FFFFFF")

        # Internal map: node_id -> callable that returns source code string
        self._preview_node_map: Dict[str, object] = {}

        self.preview_file_tree.bind("<<TreeviewSelect>>", self._on_preview_tree_select)

        # ── Right: code viewer ────────────────────────────────────────────
        code_frame = ttk.LabelFrame(split, text="📄 Generated Code", padding="6")
        split.add(code_frame, weight=2)

        preview_text = scrolledtext.ScrolledText(
            code_frame,
            wrap=tk.NONE,
            font=("Consolas", 11),
            state=tk.DISABLED,
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#E5E7EB",
            highlightcolor="#6366F1",
        )
        preview_text.pack(fill=tk.BOTH, expand=True)
        self.preview_text = preview_text

        h_scrollbar = ttk.Scrollbar(code_frame, orient=tk.HORIZONTAL, command=preview_text.xview)
        h_scrollbar.pack(fill=tk.X)
        preview_text.config(xscrollcommand=h_scrollbar.set)
        
    def create_bottom_buttons(self, parent):
        """Create wizard navigation bar"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(12, 0))
        button_frame.columnconfigure(1, weight=1)   # centre column expands

        # ── Left: utility buttons ──────────────────────────────────────────
        left_buttons = ttk.Frame(button_frame)
        left_buttons.grid(row=0, column=0, sticky=tk.W)

        ttk.Button(
            left_buttons, text="📁 Load Config",
            command=self.load_config
        ).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(
            left_buttons, text="💾 Save Config",
            command=self.save_config
        ).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(
            left_buttons, text="❌ Clear All",
            command=self.clear_all
        ).pack(side=tk.LEFT)

        # ── Centre: step indicator ─────────────────────────────────────────
        self._step_var = tk.StringVar(value="")
        ttk.Label(
            button_frame,
            textvariable=self._step_var,
            font=("Segoe UI", 10, "bold"),
            anchor="center",
        ).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=10)

        # ── Right: Back / Next / Generate ─────────────────────────────────
        right_buttons = ttk.Frame(button_frame)
        right_buttons.grid(row=0, column=2, sticky=tk.E)

        self._back_btn = ttk.Button(
            right_buttons, text="◀  Back",
            command=self._nav_back
        )
        self._back_btn.pack(side=tk.LEFT, padx=(0, 5))

        self._next_btn = ttk.Button(
            right_buttons, text="Next  ▶",
            command=self._nav_next
        )
        self._next_btn.pack(side=tk.LEFT, padx=(0, 5))

        self._gen_btn = ttk.Button(
            right_buttons,
            text="✨ Generate Files",
            command=self.generate_structure,
            style="Accent.TButton"
        )
        self._gen_btn.pack(side=tk.LEFT)

        # Set initial state
        self._update_nav_state()
        
    # ==================== Event Handlers ====================

    # ── Wizard navigation ────────────────────────────────────────────────────
    _TAB_LABELS = [
        "Step 1 of 4 — 📁 Basic Setup",
        "Step 2 of 4 — 🏗️ Entity & Fields",
        "Step 3 of 4 — ⚙️ Options",
        "Step 4 of 4 — 👁️ Preview & Generate",
    ]

    def _current_tab(self) -> int:
        """Return the index of the currently visible tab."""
        try:
            return self.notebook.index(self.notebook.select())
        except Exception:
            return 0

    def _update_nav_state(self):
        """Refresh Back/Next/Generate visibility and step label."""
        idx = self._current_tab()
        last = len(self._TAB_LABELS) - 1

        # Step label
        self._step_var.set(self._TAB_LABELS[idx])

        # Back button
        self._back_btn.config(state=tk.NORMAL if idx > 0 else tk.DISABLED)

        # Next vs Generate
        if idx < last:
            self._next_btn.pack(side=tk.LEFT, padx=(0, 5))
            self._gen_btn.pack_forget()
        else:
            self._next_btn.pack_forget()
            self._gen_btn.pack(side=tk.LEFT)

    def _nav_back(self):
        idx = self._current_tab()
        if idx > 0:
            self.notebook.select(idx - 1)

    def _nav_next(self):
        idx = self._current_tab()
        last = len(self._TAB_LABELS) - 1
        if idx < last:
            self.notebook.select(idx + 1)

    def _on_tab_changed(self, event=None):
        """Called whenever the active tab changes."""
        self._update_nav_state()
        idx = self._current_tab()
        # Auto-refresh structure preview when landing on Options tab (2)
        if idx == 2:
            self._auto_update_structure_preview()
        # Auto-refresh code preview when landing on Preview tab (3)
        elif idx == 3:
            self.update_preview()

    def _auto_update_structure_preview(self):
        """Silently refresh structure preview (no warning if feature_name blank)."""
        feature_name = self.feature_name_var.get().strip()
        if not feature_name:
            self.structure_text.config(state=tk.NORMAL)
            self.structure_text.delete("1.0", tk.END)
            self.structure_text.insert(
                "1.0",
                "Enter a feature name on the Basic Setup tab to see the file tree."
            )
            self.structure_text.config(state=tk.DISABLED)
            return
        structure = self.file_utils.generate_structure_preview(
            feature_name,
            self.use_freezed_var.get(),
            self.use_retrofit_var.get(),
            self.generate_tests_var.get(),
            sub_classes=self.sub_classes,
        )
        self.structure_text.config(state=tk.NORMAL)
        self.structure_text.delete("1.0", tk.END)
        self.structure_text.insert("1.0", structure)
        self.structure_text.config(state=tk.DISABLED)

    # ─────────────────────────────────────────────────────────────────────────

    def choose_base_path(self):
        """Open file dialog to choose base path"""
        path = filedialog.askdirectory(
            title="Select Flutter Project Root (lib folder parent)",
            initialdir=self.base_path_var.get()
        )
        if path:
            self.base_path_var.set(path)
            self.config_manager.save_last_path(path)
            
    def auto_detect_project(self):
        """Auto-detect Flutter project from current directory"""
        current_path = self.base_path_var.get()
        if not current_path:
            current_path = os.getcwd()
            
        # Look for pubspec.yaml
        path_obj = Path(current_path)
        for parent in [path_obj] + list(path_obj.parents)[:3]:
            if (parent / "pubspec.yaml").exists():
                self.base_path_var.set(str(parent))
                self.config_manager.save_last_path(str(parent))
                messagebox.showinfo("Success", f"Found Flutter project at:\n{parent}")
                return
        
        messagebox.showwarning("Not Found", "Could not find pubspec.yaml in parent directories")
        
    def add_field(self):
        """Add a field to the entity"""
        field_type = self.field_type_var.get().strip()
        field_name = self.field_name_var.get().strip()
        nullable = self.field_nullable_var.get()
        
        if not field_name:
            messagebox.showerror("Error", "Field name cannot be empty")
            return
            
        if not field_type:
            messagebox.showerror("Error", "Field type cannot be empty")
            return
        
        # Add to list
        self.entity_fields.append((field_type, field_name, nullable))
        self.update_fields_listbox()
        
        # Clear inputs
        self.field_name_var.set("")
        self.field_nullable_var.set(False)
        
    def remove_field(self):
        """Remove selected field"""
        sel = self.fields_tree.selection()
        if sel:
            idx = int(sel[0])
            self.entity_fields.pop(idx)
            self.update_fields_listbox()
        else:
            messagebox.showwarning("Warning", "Please select a field to remove")
    
    def edit_selected_field(self, event=None):
        """Edit the selected field"""
        sel = self.fields_tree.selection()
        if not sel:
            messagebox.showwarning("Warning", "Please select a field to edit")
            return

        idx = int(sel[0])
        field_type, field_name, nullable = self.entity_fields[idx]

        # Current sub-class names enrich the type combo
        sub_names       = list(self.sub_classes.keys())
        list_sub_names  = [f"List<{n}>" for n in sub_names]
        all_types = (["String", "int", "double", "bool", "DateTime",
                      "List<String>", "List<int>", "Map<String, dynamic>"]
                     + sub_names + list_sub_names + ["Custom"])

        edit_dialog = tk.Toplevel(self.root)
        edit_dialog.title("Edit Field")
        edit_dialog.geometry("400x260")
        edit_dialog.resizable(False, False)
        edit_dialog.transient(self.root)
        edit_dialog.grab_set()
        edit_dialog.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width()  // 2) - 200
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 130
        edit_dialog.geometry(f"+{x}+{y}")

        frame = ttk.Frame(edit_dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Type:", font=("Segoe UI", 10)).grid(row=0, column=0, sticky=tk.W, pady=8)
        edit_type_var   = tk.StringVar(value=field_type)
        edit_type_combo = ttk.Combobox(frame, textvariable=edit_type_var,
                                       values=all_types, width=25, font=("Segoe UI", 10))
        edit_type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=8, padx=(10, 0))

        ttk.Label(frame, text="Name:", font=("Segoe UI", 10)).grid(row=1, column=0, sticky=tk.W, pady=8)
        edit_name_var = tk.StringVar(value=field_name)
        name_entry = ttk.Entry(frame, textvariable=edit_name_var, width=27, font=("Segoe UI", 10))
        name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=8, padx=(10, 0))
        name_entry.focus_set()
        name_entry.select_range(0, tk.END)

        edit_nullable_var = tk.BooleanVar(value=nullable)
        ttk.Checkbutton(frame, text="Nullable (?)", variable=edit_nullable_var
                        ).grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=8)
        frame.columnconfigure(1, weight=1)

        def _save():
            new_type     = edit_type_var.get().strip()
            new_name     = edit_name_var.get().strip()
            new_nullable = edit_nullable_var.get()
            if not new_type or not new_name:
                messagebox.showerror("Error", "Type and name are required", parent=edit_dialog)
                return
            self.entity_fields[idx] = (new_type, new_name, new_nullable)
            self.update_fields_listbox()
            self.fields_tree.selection_set(str(idx))
            self.fields_tree.see(str(idx))
            edit_dialog.destroy()

        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        ttk.Button(btn_frame, text="💾 Save",   command=_save).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="❌ Cancel", command=edit_dialog.destroy).pack(side=tk.LEFT, padx=5)
        edit_dialog.bind('<Return>', lambda e: _save())
        edit_dialog.bind('<Escape>', lambda e: edit_dialog.destroy())
            
    def clear_fields(self):
        """Clear all fields"""
        if messagebox.askyesno("Confirm", "Clear all fields?"):
            self.entity_fields.clear()
            self.sub_classes.clear()
            if hasattr(self, 'parse_status_var'):
                self.parse_status_var.set("")
            self.update_fields_listbox()
            self.update_sub_classes_tree()
            
    def update_fields_listbox(self):
        """Rebuild the fields Treeview table."""
        if not hasattr(self, 'fields_tree'):
            return
        tree = self.fields_tree
        tree.delete(*tree.get_children())
        for i, (ftype, fname, fnullable) in enumerate(self.entity_fields):
            tag = "nullable_yes" if fnullable else "nullable_no"
            tree.insert("", tk.END, iid=str(i),
                        values=(ftype, fname, "✓" if fnullable else "–"),
                        tags=(tag,))


    def update_sub_classes_tree(self):
        """Refresh the sub-classes Treeview from self.sub_classes."""
        if not hasattr(self, 'sub_classes_tree'):
            return
        tree = self.sub_classes_tree
        tree.delete(*tree.get_children())

        if not self.sub_classes:
            tree.insert(
                "", tk.END,
                text="  (none — paste a multi-class schema / JSON, or use ➕ Add Sub-Class)",
                values=("", ""),
                tags=("placeholder",),
            )
            self._refresh_type_combo()
            return

        for cls_name, fields in self.sub_classes.items():
            sc_feature = self.file_utils.pascal_to_snake_case(cls_name)
            label = f"  {cls_name}   \u2192  {sc_feature}.dart  /  {sc_feature}_model.dart"
            parent = tree.insert(
                "", tk.END,
                iid=cls_name,          # use class name as node ID for easy lookup
                text=label,
                values=("", ""),
                open=True,
                tags=("class_row",),
            )
            for ftype, fname, fnullable in fields:
                tree.insert(
                    parent, tk.END,
                    text=f"    {fname}",
                    values=(ftype, "\u2713" if fnullable else "\u2013"),
                    tags=("field_row",),
                )

        self._refresh_type_combo()

    def _refresh_type_combo(self):
        """Add sub-class type names (and List<X>) to the Add-Field type combo."""
        if not hasattr(self, 'field_type_combo'):
            return
        base = ["String", "int", "double", "bool", "DateTime",
                "List<String>", "List<int>", "Map<String, dynamic>"]
        sub  = list(self.sub_classes.keys())
        list_sub = [f"List<{n}>" for n in sub]
        self.field_type_combo["values"] = base + sub + list_sub + ["Custom"]

    # ─────────────────────────────────────────────────────────────────────────
    # Manual sub-class management
    # ─────────────────────────────────────────────────────────────────────────

    def _sub_class_editor_dialog(self, title: str,
                                 initial_name: str = "",
                                 initial_fields=None,
                                 name_locked: bool = False):
        """
        Generic dialog for adding or editing a sub-class.
        Returns (class_name, fields, add_as_field, list_type) or None on cancel.
        """
        if initial_fields is None:
            initial_fields = []

        dlg = tk.Toplevel(self.root)
        dlg.title(title)
        dlg.geometry("560x600")
        dlg.resizable(True, True)
        dlg.transient(self.root)
        dlg.grab_set()
        dlg.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width()  // 2) - 280
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 300
        dlg.geometry(f"+{x}+{y}")

        result = [None]
        dialog_fields = list(initial_fields)   # local copy

        outer = ttk.Frame(dlg, padding="12")
        outer.pack(fill=tk.BOTH, expand=True)

        # ── Class name ──────────────────────────────────────────────────────
        name_row = ttk.Frame(outer)
        name_row.pack(fill=tk.X, pady=(0, 8))
        ttk.Label(name_row, text="Class Name (PascalCase):", font=("Segoe UI", 10)).pack(side=tk.LEFT)
        cls_name_var = tk.StringVar(value=initial_name)
        cls_name_entry = ttk.Entry(name_row, textvariable=cls_name_var,
                                   font=("Segoe UI", 11), width=28)
        cls_name_entry.pack(side=tk.LEFT, padx=(8, 0), fill=tk.X, expand=True)
        if name_locked:
            cls_name_entry.config(state="disabled")

        # ── Fields table ────────────────────────────────────────────────────
        tbl_frame = ttk.LabelFrame(outer, text="Fields", padding="8")
        tbl_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        tbl_vsb = ttk.Scrollbar(tbl_frame, orient=tk.VERTICAL)
        tbl_vsb.pack(side=tk.RIGHT, fill=tk.Y)
        tbl = ttk.Treeview(tbl_frame, columns=("type", "name", "nullable"),
                           show="headings", height=8,
                           yscrollcommand=tbl_vsb.set)
        tbl.heading("type",     text="Type")
        tbl.heading("name",     text="Field Name")
        tbl.heading("nullable", text="Null?")
        tbl.column("type",     width=140, stretch=True)
        tbl.column("name",     width=160, stretch=True)
        tbl.column("nullable", width=50,  stretch=False, anchor=tk.CENTER)
        tbl.pack(fill=tk.BOTH, expand=True)
        tbl_vsb.config(command=tbl.yview)

        def _refresh_tbl():
            tbl.delete(*tbl.get_children())
            for i, (ft, fn, fnul) in enumerate(dialog_fields):
                tbl.insert("", tk.END, iid=str(i),
                           values=(ft, fn, "\u2713" if fnul else "\u2013"))

        _refresh_tbl()

        # ── Mini add field form ──────────────────────────────────────────────
        add_row = ttk.LabelFrame(outer, text="Add / Edit Field", padding="8")
        add_row.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(add_row, text="Type:").grid(row=0, column=0, sticky=tk.W)
        d_type_var = tk.StringVar(value="String")
        d_type_combo = ttk.Combobox(add_row, textvariable=d_type_var, width=20,
                                    values=["String", "int", "double", "bool", "DateTime",
                                            "List<String>", "List<int>", "Map<String, dynamic>",
                                            "Custom"])
        d_type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(6, 12))

        ttk.Label(add_row, text="Name:").grid(row=0, column=2, sticky=tk.W)
        d_name_var = tk.StringVar()
        ttk.Entry(add_row, textvariable=d_name_var, width=18).grid(row=0, column=3, sticky=(tk.W, tk.E), padx=(6, 12))

        d_null_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(add_row, text="Nullable", variable=d_null_var).grid(row=0, column=4, sticky=tk.W)

        add_row.columnconfigure(1, weight=1)
        add_row.columnconfigure(3, weight=1)

        def _add_or_edit_field():
            ft = d_type_var.get().strip()
            fn = d_name_var.get().strip()
            if not ft or not fn:
                messagebox.showerror("Error", "Type and name are required", parent=dlg)
                return
            sel = tbl.selection()
            if sel:
                # edit selected
                idx = int(sel[0])
                dialog_fields[idx] = (ft, fn, d_null_var.get())
            else:
                dialog_fields.append((ft, fn, d_null_var.get()))
            _refresh_tbl()
            d_name_var.set("")
            d_null_var.set(False)

        def _delete_field():
            sel = tbl.selection()
            if sel:
                dialog_fields.pop(int(sel[0]))
                _refresh_tbl()

        def _on_tbl_select(e):
            sel = tbl.selection()
            if sel:
                ft, fn, fnul = dialog_fields[int(sel[0])]
                d_type_var.set(ft)
                d_name_var.set(fn)
                d_null_var.set(fnul)

        tbl.bind("<<TreeviewSelect>>", _on_tbl_select)

        mini_btns = ttk.Frame(add_row)
        mini_btns.grid(row=1, column=0, columnspan=5, pady=(6, 0), sticky=tk.W)
        ttk.Button(mini_btns, text="\u2795 Add / Update", command=_add_or_edit_field).pack(side=tk.LEFT, padx=2)
        ttk.Button(mini_btns, text="\ud83d\uddd1\ufe0f Remove",       command=_delete_field).pack(side=tk.LEFT, padx=2)

        # ── "Also add as field" option ────────────────────────────────────
        opt_frame = ttk.Frame(outer)
        opt_frame.pack(fill=tk.X, pady=(0, 8))
        add_as_field_var  = tk.BooleanVar(value=True)
        list_type_var     = tk.BooleanVar(value=False)
        ttk.Checkbutton(opt_frame, text="Also add this class as a field in the main entity",
                        variable=add_as_field_var).pack(side=tk.LEFT)
        ttk.Checkbutton(opt_frame, text="as List<>",
                        variable=list_type_var).pack(side=tk.LEFT, padx=(8, 0))

        # ── Save / Cancel ─────────────────────────────────────────────────
        def _save():
            cls = cls_name_var.get().strip()
            if not cls:
                messagebox.showerror("Error", "Class name is required", parent=dlg)
                return
            if not cls[0].isupper():
                messagebox.showerror("Error", "Class name must start with uppercase (PascalCase)", parent=dlg)
                return
            if not dialog_fields:
                messagebox.showerror("Error", "Add at least one field", parent=dlg)
                return
            result[0] = (cls, list(dialog_fields), add_as_field_var.get(), list_type_var.get())
            dlg.destroy()

        foot = ttk.Frame(outer)
        foot.pack(fill=tk.X)
        ttk.Button(foot, text="\ud83d\udcbe  Save Sub-Class", command=_save).pack(side=tk.LEFT, padx=4)
        ttk.Button(foot, text="\u274c Cancel", command=dlg.destroy).pack(side=tk.LEFT, padx=4)
        dlg.bind("<Escape>", lambda e: dlg.destroy())

        if not name_locked:
            cls_name_entry.focus_set()

        dlg.wait_window()
        return result[0]

    def add_sub_class_dialog(self):
        """Add a new sub-class manually."""
        res = self._sub_class_editor_dialog("Add Sub-Class")
        if res is None:
            return
        cls_name, fields, add_as_field, as_list = res
        self.sub_classes[cls_name] = fields
        self.update_sub_classes_tree()
        if add_as_field:
            field_type = f"List<{cls_name}>" if as_list else cls_name
            # avoid duplicate field names
            existing = {f[1] for f in self.entity_fields}
            fname = self.file_utils.pascal_to_snake_case(cls_name)
            if fname in existing:
                fname = fname + "_data"
            self.entity_fields.append((field_type, fname, False))
            self.update_fields_listbox()
        status = f"\u2705 Sub-class '{cls_name}' added manually ({len(fields)} fields)"
        if hasattr(self, 'parse_status_var'):
            self.parse_status_var.set(status)

    def edit_sub_class_dialog(self):
        """Edit the currently selected sub-class."""
        if not hasattr(self, 'sub_classes_tree'):
            return
        sel = self.sub_classes_tree.selection()
        if not sel:
            messagebox.showwarning("Warning", "Please select a sub-class row to edit", parent=self.root)
            return
        cls_name = sel[0]
        if cls_name not in self.sub_classes:
            messagebox.showwarning("Warning", "Please select the class name row (not a field row)", parent=self.root)
            return
        res = self._sub_class_editor_dialog(f"Edit Sub-Class: {cls_name}",
                                            initial_name=cls_name,
                                            initial_fields=self.sub_classes[cls_name],
                                            name_locked=True)
        if res is None:
            return
        _, fields, _, _ = res
        self.sub_classes[cls_name] = fields
        self.update_sub_classes_tree()

    def remove_sub_class(self):
        """Remove the currently selected sub-class."""
        if not hasattr(self, 'sub_classes_tree'):
            return
        sel = self.sub_classes_tree.selection()
        if not sel:
            messagebox.showwarning("Warning", "Please select a sub-class to remove")
            return
        cls_name = sel[0]
        if cls_name not in self.sub_classes:
            messagebox.showwarning("Warning", "Please select the class name row (not a field row)")
            return
        if messagebox.askyesno("Confirm", f"Remove sub-class '{cls_name}'?"):
            del self.sub_classes[cls_name]
            self.update_sub_classes_tree()

    # ─────────────────────────────────────────────────────────────────────────
    # JSON parsing
    # ─────────────────────────────────────────────────────────────────────────

    def _json_val_to_dart_type(self, val, key_name: str = "", acc=None) -> str:
        """Map a JSON sample value to its Dart type, collecting nested sub-classes."""
        if val is None:
            return "dynamic"
        if isinstance(val, bool):
            return "bool"
        if isinstance(val, int):
            return "int"
        if isinstance(val, float):
            return "double"
        if isinstance(val, str):
            return "String"
        if isinstance(val, dict):
            cls = (key_name[0].upper() + key_name[1:]) if key_name else "SubObject"
            if acc is not None and cls not in acc:
                acc[cls] = self._json_dict_to_fields(val, acc)
            return cls
        if isinstance(val, list):
            if not val:
                return "List<dynamic>"
            sample = next((v for v in val if v is not None), val[0])
            singular = key_name.rstrip("s") if key_name.endswith("s") and len(key_name) > 1 else key_name + "Item"
            item_t = self._json_val_to_dart_type(sample, singular, acc)
            return f"List<{item_t}>"
        return "dynamic"

    def _json_dict_to_fields(self, d: dict, acc=None):
        """Convert a JSON dict to a list of (type, name, nullable) tuples."""
        fields = []
        for key, val in d.items():
            dart_type = self._json_val_to_dart_type(val, key, acc)
            fields.append((dart_type, key, val is None))
        return fields

    def _parse_from_json(self, json_str: str):
        """Parse a JSON string and populate entity_fields + sub_classes."""
        import json as _json
        try:
            data = _json.loads(json_str)
        except _json.JSONDecodeError as exc:
            messagebox.showerror("JSON Parse Error", f"Invalid JSON:\n{exc}")
            return

        if isinstance(data, list):
            if not data or not isinstance(data[0], dict):
                messagebox.showerror("JSON Parse Error", "Expected a JSON object or array of objects")
                return
            data = data[0]

        if not isinstance(data, dict):
            messagebox.showerror("JSON Parse Error", "Expected a JSON object at the root level")
            return

        sub_acc = {}
        fields  = self._json_dict_to_fields(data, sub_acc)

        if not self.feature_name_var.get().strip():
            self.feature_name_var.set("my_feature")

        existing = {f[1] for f in self.entity_fields}
        self.entity_fields.extend(f for f in fields if f[1] not in existing)
        self.update_fields_listbox()

        for cls_name, cls_fields in sub_acc.items():
            if cls_name not in self.sub_classes:
                self.sub_classes[cls_name] = cls_fields
        self.update_sub_classes_tree()

        parts = [f"\u2705 Parsed from JSON: {len(fields)} fields"]
        for sc, sf in sub_acc.items():
            parts.append(f"   \u21b3 Sub-class: {sc} ({len(sf)} fields)")
        if hasattr(self, 'parse_status_var'):
            self.parse_status_var.set("\n".join(parts))

        messagebox.showinfo(
            "JSON Parsed",
            f"Parsed {len(fields)} fields"
            + (f" and {len(sub_acc)} sub-class(es)" if sub_acc else "")
            + " from JSON."
        )

    def load_json_example(self):
        """Load a sample JSON into the code input area."""
        example = '''{
  "id": 1,
  "title": "Welcome",
  "isActive": true,
  "score": 9.5,
  "tags": ["flutter", "dart"],
  "author": {
    "id": 42,
    "name": "Alice",
    "email": "alice@example.com"
  },
  "members": [
    {"id": 2, "name": "Bob", "role": "admin"}
  ]
}'''
        self.code_input.delete("1.0", tk.END)
        self.code_input.insert("1.0", example)
            
    def parse_entity_code(self):
        """Parse entity/model code or raw JSON to extract fields.

        Supports:
         • Multi-class Dart schemas  (Welcome + Member)
         • Single-class Dart models  (class Foo { ... })
         • Raw JSON objects / arrays — auto-detected by leading { or [
        """
        code = self.code_input.get("1.0", tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "Please paste code first")
            return

        # ── JSON auto-detection ────────────────────────────────────────────
        if code.startswith(("{", "[")):
            self._parse_from_json(code)
            return

        # ── Try multi-class path first ─────────────────────────────────────
        all_classes = self.file_utils.extract_all_classes_from_code(code)

        if len(all_classes) > 1:
            primary_name, sub_classes = self.file_utils.get_primary_and_sub_classes(all_classes)

            if primary_name:
                primary_fields = all_classes[primary_name]
                # Auto-set feature name from primary class if blank
                if not self.feature_name_var.get().strip():
                    self.feature_name_var.set(
                        self.file_utils.pascal_to_snake_case(primary_name)
                    )

                # Store primary fields
                existing_names = {f[1] for f in self.entity_fields}
                new_fields = [f for f in primary_fields if f[1] not in existing_names]
                self.entity_fields.extend(new_fields)
                self.update_fields_listbox()

                # Store sub-classes
                self.sub_classes = sub_classes
                self.update_sub_classes_tree()

                # Build status message
                sub_names = list(sub_classes.keys())
                status_parts = [
                    f"✅ Primary class: {primary_name} ({len(primary_fields)} fields)",
                ]
                for sc_name, sc_fields in sub_classes.items():
                    status_parts.append(f"   ↳ Sub-class: {sc_name} ({len(sc_fields)} fields) — will generate separate files")
                self.parse_status_var.set("\n".join(status_parts))

                messagebox.showinfo(
                    "Multi-class schema detected",
                    f"Detected {len(all_classes)} classes:\n\n"
                    + "\n".join(
                        f"  • {n} ({len(f)} fields)" + (" [PRIMARY]" if n == primary_name else " [sub-class]")
                        for n, f in all_classes.items()
                    )
                    + f"\n\nPrimary entity: {primary_name}\n"
                    + f"Sub-classes that will get own files: {', '.join(sub_names)}"
                )
                return

        # ── Single-class / bare-field fallback ────────────────────────────
        if len(all_classes) == 1:
            class_name, fields = next(iter(all_classes.items()))
            if not self.feature_name_var.get().strip():
                self.feature_name_var.set(self.file_utils.pascal_to_snake_case(class_name))
            existing_names = {f[1] for f in self.entity_fields}
            new_fields = [f for f in fields if f[1] not in existing_names]
            if new_fields:
                self.entity_fields.extend(new_fields)
                self.update_fields_listbox()
                self.sub_classes = {}
                self.update_sub_classes_tree()
                self.parse_status_var.set(f"✅ Parsed {len(new_fields)} fields from class {class_name}")
                messagebox.showinfo("Success", f"Parsed {len(new_fields)} new fields (skipped {len(fields) - len(new_fields)} duplicates)")
            else:
                messagebox.showinfo("Info", f"All {len(fields)} fields already exist")
            return

        # ── Legacy bare-field list ─────────────────────────────────────────
        fields = self.file_utils.extract_fields_from_code(code)
        if fields:
            existing_names = {f[1] for f in self.entity_fields}
            new_fields = [f for f in fields if f[1] not in existing_names]
            if new_fields:
                self.entity_fields.extend(new_fields)
                self.update_fields_listbox()
                self.sub_classes = {}
                self.update_sub_classes_tree()
                self.parse_status_var.set(f"✅ Parsed {len(new_fields)} fields")
                messagebox.showinfo("Success", f"Parsed {len(new_fields)} new fields (skipped {len(fields) - len(new_fields)} duplicates)")
            else:
                messagebox.showinfo("Info", f"All {len(fields)} fields already exist")
        else:
            self.parse_status_var.set("")
            messagebox.showwarning("Warning", "No fields found in code.\n\nSupported formats:\n- int? id;\n- final String name;\n- this.name,\n- required this.name,")
            
    def load_example_code(self):
        """Load example entity code (multi-class demo)"""
        example = """class Squad {
  String squadName;
  String homeTown;
  int formed;
  bool active;
  List<Member> members;

  Squad({
    required this.squadName,
    required this.homeTown,
    required this.formed,
    required this.active,
    required this.members,
  });
}

class Member {
  String name;
  int age;
  String secretIdentity;
  List<String> powers;

  Member({
    required this.name,
    required this.age,
    required this.secretIdentity,
    required this.powers,
  });
}"""
        self.code_input.delete("1.0", tk.END)
        self.code_input.insert("1.0", example)
        
    def update_structure_preview(self):
        """Update file structure preview (called by the manual Refresh button)."""
        feature_name = self.feature_name_var.get().strip()
        if not feature_name:
            messagebox.showwarning("Warning", "Please enter a feature name first")
            return
        self._auto_update_structure_preview()
        
    def update_preview(self):
        """Rebuild the file tree in the Preview tab."""
        # Clear tree
        for item in self.preview_file_tree.get_children():
            self.preview_file_tree.delete(item)
        self._preview_node_map.clear()

        # Clear code viewer
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete("1.0", tk.END)
        self.preview_text.config(state=tk.DISABLED)

        feature_name = self.feature_name_var.get().strip()
        if not feature_name or not self.entity_fields:
            self.preview_file_tree.insert(
                "", tk.END,
                text="⚠  Configure feature name and add fields first",
                tags=("gen_file",)
            )
            return

        sub_names = list(self.sub_classes.keys())
        fn = feature_name
        snake = FileUtils.pascal_to_snake_case(fn)
        use_freezed = self.use_freezed_var.get()
        use_dartz   = self.use_dartz_var.get()
        use_riverpod = self.use_riverpod_var.get()
        use_retrofit = self.use_retrofit_var.get()
        use_hive     = self.use_hive_var.get()
        req_auth     = self.requires_auth_var.get()
        existing_dio = self.existing_dio_provider_var.get()
        use_pag      = self.use_pagination_var.get()
        pag_type     = self.pagination_type_var.get()

        def _folder(parent, label):
            return self.preview_file_tree.insert(
                parent, tk.END, text=f"\U0001f4c1 {label}", open=True, tags=("folder",)
            )

        def _file(parent, filename, gen_fn):
            nid = self.preview_file_tree.insert(
                parent, tk.END, text=f"   \U0001f4c4 {filename}", tags=("dart_file",)
            )
            self._preview_node_map[nid] = gen_fn

        # ── root ────────────────────────────────────────────────────
        root_node = _folder("", f"lib/features/{snake}/")

        # ── data/ ───────────────────────────────────────────────────
        data_node    = _folder(root_node, "data/")
        ds_node      = _folder(data_node, "datasources/")

        _file(ds_node, f"{snake}_remote_data_source.dart",
              lambda fn=fn, ur=use_retrofit, uh=use_hive, up=use_pag, pt=pag_type:
              DataSourceGenerator(fn, ur, uh, use_pagination=up, pagination_type=pt).generate_remote())

        if use_hive:
            _file(ds_node, f"{snake}_local_data_source.dart",
                  lambda fn=fn, ur=use_retrofit, uh=use_hive, up=use_pag, pt=pag_type:
                  DataSourceGenerator(fn, ur, uh, use_pagination=up, pagination_type=pt).generate_local())

        models_node  = _folder(data_node, "models/")
        _file(models_node, f"{snake}_model.dart",
              lambda fn=fn, flds=self.entity_fields, uf=use_freezed, sn=sub_names:
              ModelGenerator(fn, flds, uf, sub_class_names=sn).generate())

        for sub_name, sub_fields in self.sub_classes.items():
            sub_snake = FileUtils.pascal_to_snake_case(sub_name)
            _file(models_node, f"{sub_snake}_model.dart",
                  lambda sn=sub_name, sf=list(sub_fields), uf=use_freezed:
                  ModelGenerator(sn, sf, uf).generate())

        repo_data_node = _folder(data_node, "repositories/")
        _file(repo_data_node, f"{snake}_repository_impl.dart",
              lambda fn=fn, ud=use_dartz:
              RepositoryGenerator(fn, ud, is_impl=True).generate())

        # ── domain/ ─────────────────────────────────────────────────
        domain_node    = _folder(root_node, "domain/")
        entities_node  = _folder(domain_node, "entities/")

        _file(entities_node, f"{snake}.dart",
              lambda fn=fn, flds=self.entity_fields, uf=use_freezed, sn=sub_names:
              EntityGenerator(fn, flds, uf, sub_class_names=sn).generate())

        for sub_name, sub_fields in self.sub_classes.items():
            sub_snake = FileUtils.pascal_to_snake_case(sub_name)
            _file(entities_node, f"{sub_snake}.dart",
                  lambda sn=sub_name, sf=list(sub_fields), uf=use_freezed:
                  EntityGenerator(sn, sf, uf).generate())

        repo_domain_node = _folder(domain_node, "repositories/")
        _file(repo_domain_node, f"{snake}_repository.dart",
              lambda fn=fn, ud=use_dartz:
              RepositoryGenerator(fn, ud).generate())

        usecases_node = _folder(domain_node, "usecases/")
        _file(usecases_node, f"get_{snake}.dart",
              lambda fn=fn, ud=use_dartz:
              UseCaseGenerator(fn, ud).generate())

        # ── presentation/ ────────────────────────────────────────────
        pres_node = _folder(root_node, "presentation/")
        prov_node = _folder(pres_node, "providers/")
        _file(prov_node, f"{snake}_providers.dart",
              lambda fn=fn, urp=use_riverpod, ra=req_auth, ed=existing_dio, up=use_pag, pt=pag_type:
              ProviderGenerator(fn, urp, requires_auth=ra,
                                existing_dio_provider=ed,
                                use_pagination=up, pagination_type=pt).generate())

        # ── tests/ (optional) ────────────────────────────────────────
        if self.generate_tests_var.get():
            test_gen = TestGenerator(fn, self.entity_fields, sub_names)
            test_root = _folder("", f"test/features/{snake}/")
            test_data   = _folder(test_root, "data/")
            test_domain = _folder(test_root, "domain/")

            _file(test_data, f"{snake}_model_test.dart",
                  lambda tg=test_gen: tg.generate_model_test())
            _file(test_data, f"{snake}_repository_impl_test.dart",
                  lambda tg=test_gen: tg.generate_repository_test())
            _file(test_domain, f"{snake}_entity_test.dart",
                  lambda tg=test_gen: tg.generate_entity_test())
            _file(test_domain, f"get_{snake}_usecase_test.dart",
                  lambda tg=test_gen: tg.generate_usecase_test())

            helpers_node = _folder("", "test/helpers/")
            _file(helpers_node, f"{snake}_fixture.dart",
                  lambda tg=test_gen: tg.generate_fixture())

        # ── core/ (optional) ─────────────────────────────────────────
        if (self.use_pagination_var.get()
                or self.generate_dio_config_var.get()
                or self.generate_common_models_var.get()
                or self.generate_common_widgets_var.get()):

            core_root = _folder("", "lib/core/")

            if self.use_pagination_var.get():
                pag_gen   = PaginationGenerator(pag_type)
                pag_node  = _folder(core_root, "models/  (pagination)")
                _file(pag_node, "paginated_response.dart",
                      lambda g=pag_gen: g.generate_paginated_response_model())
                _file(pag_node, "paginated_state.dart",
                      lambda g=pag_gen: g.generate_pagination_state_model())
                _file(pag_node, "pagination_mixin.dart",
                      lambda g=pag_gen: g.generate_pagination_mixin())
                pag_w_node = _folder(core_root, "widgets/  (pagination)")
                _file(pag_w_node, "paginated_list_view.dart",
                      lambda g=pag_gen: g.generate_pagination_widget())

            if self.generate_dio_config_var.get():
                dio_gen  = DioGenerator()
                dio_node = _folder(core_root, "network/")
                for fname_dio, gen_fn in dio_gen.generate_all_files().items():
                    # gen_fn is the content string; wrap in a lambda that returns it
                    _file(dio_node, fname_dio,
                          (lambda c=gen_fn: lambda: c)())

            if self.generate_common_models_var.get():
                cm_gen  = CommonModelsGenerator()
                cm_node = _folder(core_root, "models/")
                for fname_cm, gen_fn in cm_gen.generate_all_models().items():
                    _file(cm_node, fname_cm,
                          (lambda c=gen_fn: lambda: c)())

            if self.generate_common_widgets_var.get():
                cw_gen  = CommonWidgetsGenerator()
                cw_node = _folder(core_root, "widgets/")
                for fname_cw, gen_fn in cw_gen.generate_all_widgets().items():
                    _file(cw_node, fname_cw,
                          (lambda c=gen_fn: lambda: c)())

        # Show a hint in the code pane
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.insert("1.0",
            "// \u2190 Click any .dart file in the tree to preview its generated code")
        self.preview_text.config(state=tk.DISABLED)

    def _on_preview_tree_select(self, event=None):
        """Show generated code for the selected .dart file."""
        sel = self.preview_file_tree.selection()
        if not sel:
            return
        node_id = sel[0]
        gen_fn = self._preview_node_map.get(node_id)
        if gen_fn is None:
            return  # folder node — nothing to show

        try:
            code = gen_fn()
        except Exception as exc:
            code = f"// Error generating preview:\n// {exc}"

        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete("1.0", tk.END)
        self.preview_text.insert("1.0", code)
        self.preview_text.config(state=tk.DISABLED)
        
    def load_config(self):
        """Load configuration from JSON file"""
        filename = filedialog.askopenfilename(
            title="Load Configuration",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'r') as f:
                    config = json.load(f)
                
                # Load values
                self.feature_name_var.set(config.get("feature_name", ""))
                self.base_path_var.set(config.get("base_path", ""))
                self.use_freezed_var.set(config.get("use_freezed", True))
                self.use_dartz_var.set(config.get("use_dartz", True))
                self.use_riverpod_var.set(config.get("use_riverpod", True))
                self.use_retrofit_var.set(config.get("use_retrofit", False))
                self.use_hive_var.set(config.get("use_hive", True))
                self.generate_tests_var.set(config.get("generate_tests", False))
                
                # Load new config values
                self.requires_auth_var.set(config.get("requires_auth", True))
                self.existing_dio_provider_var.set(config.get("existing_dio_provider", ""))
                self.use_pagination_var.set(config.get("use_pagination", False))
                self.pagination_type_var.set(config.get("pagination_type", "offset"))
                
                # Load fields
                self.entity_fields = [tuple(f) for f in config.get("fields", [])]
                self.update_fields_listbox()
                self.sub_classes = {k: [tuple(f) for f in v] for k, v in config.get("sub_classes", {}).items()}
                self.update_sub_classes_tree()
                
                messagebox.showinfo("Success", "Configuration loaded successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load config: {str(e)}")
                
    def save_config(self):
        """Save current configuration to JSON file"""
        filename = filedialog.asksaveasfilename(
            title="Save Configuration",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                config = {
                    "feature_name": self.feature_name_var.get(),
                    "base_path": self.base_path_var.get(),
                    "use_freezed": self.use_freezed_var.get(),
                    "use_dartz": self.use_dartz_var.get(),
                    "use_riverpod": self.use_riverpod_var.get(),
                    "use_retrofit": self.use_retrofit_var.get(),
                    "use_hive": self.use_hive_var.get(),
                    "generate_tests": self.generate_tests_var.get(),
                    "requires_auth": self.requires_auth_var.get(),
                    "existing_dio_provider": self.existing_dio_provider_var.get(),
                    "use_pagination": self.use_pagination_var.get(),
                    "pagination_type": self.pagination_type_var.get(),
                    "fields": self.entity_fields,
                    "sub_classes": {k: list(v) for k, v in self.sub_classes.items()}
                }
                
                with open(filename, 'w') as f:
                    json.dump(config, f, indent=2)
                
                messagebox.showinfo("Success", "Configuration saved successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save config: {str(e)}")
                
    def clear_all(self):
        """Clear all inputs"""
        if messagebox.askyesno("Confirm", "Clear all inputs?"):
            self.feature_name_var.set("")
            self.entity_fields.clear()
            self.sub_classes.clear()
            if hasattr(self, 'parse_status_var'):
                self.parse_status_var.set("")
            self.update_fields_listbox()
            self.update_sub_classes_tree()
            self.code_input.delete("1.0", tk.END)
            
    def generate_structure(self):
        """Generate the complete feature structure"""
        # Validate inputs
        feature_name = self.feature_name_var.get().strip()
        base_path = self.base_path_var.get().strip()
        
        if not feature_name:
            messagebox.showerror("Error", "Feature name is required")
            return
            
        if not base_path:
            messagebox.showerror("Error", "Base path is required")
            return
            
        if not self.entity_fields:
            messagebox.showerror("Error", "At least one field is required")
            return
        
        try:
            sub_names = list(self.sub_classes.keys())

            # Create generators (pass sub_class_names so imports/types are correct)
            entity_gen = EntityGenerator(feature_name, self.entity_fields, self.use_freezed_var.get(), sub_class_names=sub_names)
            model_gen = ModelGenerator(feature_name, self.entity_fields, self.use_freezed_var.get(), sub_class_names=sub_names)
            repo_gen = RepositoryGenerator(feature_name, self.use_dartz_var.get())
            usecase_gen = UseCaseGenerator(feature_name, self.use_dartz_var.get())
            provider_gen = ProviderGenerator(
                feature_name, 
                self.use_riverpod_var.get(),
                requires_auth=self.requires_auth_var.get(),
                existing_dio_provider=self.existing_dio_provider_var.get(),
                use_pagination=self.use_pagination_var.get(),
                pagination_type=self.pagination_type_var.get()
            )
            datasource_gen = DataSourceGenerator(
                feature_name, 
                self.use_retrofit_var.get(), 
                self.use_hive_var.get(),
                use_pagination=self.use_pagination_var.get(),
                pagination_type=self.pagination_type_var.get()
            )
            
            # Generate files
            feature_path = Path(base_path) / "lib" / "features" / feature_name
            
            # Create directories
            self.file_utils.create_feature_structure(feature_path)
            
            # Write files
            files_created = []
            
            # Entity
            entity_file = feature_path / "domain" / "entities" / f"{feature_name}.dart"
            self.file_utils.write_file(entity_file, entity_gen.generate())
            files_created.append(str(entity_file))
            
            # Model
            model_file = feature_path / "data" / "models" / f"{feature_name}_model.dart"
            self.file_utils.write_file(model_file, model_gen.generate())
            files_created.append(str(model_file))

            # ── Sub-class entity & model files ────────────────────────────
            for sc_class_name, sc_fields in self.sub_classes.items():
                sc_feature = self.file_utils.pascal_to_snake_case(sc_class_name)

                # Sub-entity (no sub-sub-class names needed here)
                sc_entity_gen = EntityGenerator(
                    sc_feature, sc_fields, self.use_freezed_var.get()
                )
                sc_entity_file = feature_path / "domain" / "entities" / f"{sc_feature}.dart"
                self.file_utils.write_file(sc_entity_file, sc_entity_gen.generate())
                files_created.append(str(sc_entity_file))

                # Sub-model
                sc_model_gen = ModelGenerator(
                    sc_feature, sc_fields, self.use_freezed_var.get()
                )
                sc_model_file = feature_path / "data" / "models" / f"{sc_feature}_model.dart"
                self.file_utils.write_file(sc_model_file, sc_model_gen.generate())
                files_created.append(str(sc_model_file))
            
            # Repository interface
            repo_file = feature_path / "domain" / "repositories" / f"{feature_name}_repository.dart"
            self.file_utils.write_file(repo_file, repo_gen.generate())
            files_created.append(str(repo_file))
            
            # Repository implementation
            repo_impl_file = feature_path / "data" / "repositories" / f"{feature_name}_repository_impl.dart"
            self.file_utils.write_file(repo_impl_file, repo_gen.generate(is_impl=True))
            files_created.append(str(repo_impl_file))
            
            # UseCase
            usecase_file = feature_path / "domain" / "usecases" / f"get_{feature_name}.dart"
            self.file_utils.write_file(usecase_file, usecase_gen.generate())
            files_created.append(str(usecase_file))
            
            # Data sources
            remote_ds_file = feature_path / "data" / "datasources" / f"{feature_name}_remote_data_source.dart"
            local_ds_file = feature_path / "data" / "datasources" / f"{feature_name}_local_data_source.dart"
            
            self.file_utils.write_file(remote_ds_file, datasource_gen.generate_remote())
            self.file_utils.write_file(local_ds_file, datasource_gen.generate_local())
            files_created.append(str(remote_ds_file))
            files_created.append(str(local_ds_file))
            
            # Providers
            provider_file = feature_path / "providers" / f"{feature_name}_providers.dart"
            self.file_utils.write_file(provider_file, provider_gen.generate())
            files_created.append(str(provider_file))
            
            # Generate pagination models if enabled
            if self.use_pagination_var.get():
                pagination_gen = PaginationGenerator(self.pagination_type_var.get())
                core_path = Path(base_path) / "lib" / "core" / "models"
                
                # Check if pagination files already exist
                paginated_response_file = core_path / "paginated_response.dart"
                paginated_state_file = core_path / "paginated_state.dart"
                pagination_mixin_file = core_path / "pagination_mixin.dart"
                paginated_list_view_file = Path(base_path) / "lib" / "core" / "widgets" / "paginated_list_view.dart"
                
                if not paginated_response_file.exists():
                    self.file_utils.write_file(paginated_response_file, pagination_gen.generate_paginated_response_model())
                    files_created.append(str(paginated_response_file))
                
                if not paginated_state_file.exists():
                    self.file_utils.write_file(paginated_state_file, pagination_gen.generate_pagination_state_model())
                    files_created.append(str(paginated_state_file))
                
                if not pagination_mixin_file.exists():
                    self.file_utils.write_file(pagination_mixin_file, pagination_gen.generate_pagination_mixin())
                    files_created.append(str(pagination_mixin_file))
                
                if not paginated_list_view_file.exists():
                    self.file_utils.write_file(paginated_list_view_file, pagination_gen.generate_pagination_widget())
                    files_created.append(str(paginated_list_view_file))
            
            # Generate common templates if enabled
            core_path = Path(base_path) / "lib" / "core"
            
            # Generate Dio configuration files
            if self.generate_dio_config_var.get():
                dio_gen = DioGenerator()
                dio_path = core_path / "network"
                
                dio_files = dio_gen.generate_all_files()
                for filename, content in dio_files.items():
                    file_path = dio_path / filename
                    if not file_path.exists():
                        self.file_utils.write_file(file_path, content)
                        files_created.append(str(file_path))
            
            # Generate common models
            if self.generate_common_models_var.get():
                common_models_gen = CommonModelsGenerator()
                models_path = core_path / "models"
                
                common_models = common_models_gen.generate_all_models()
                for filename, content in common_models.items():
                    file_path = models_path / filename
                    if not file_path.exists():
                        self.file_utils.write_file(file_path, content)
                        files_created.append(str(file_path))
            
            # Generate common widgets
            if self.generate_common_widgets_var.get():
                common_widgets_gen = CommonWidgetsGenerator()
                widgets_path = core_path / "widgets"
                
                common_widgets = common_widgets_gen.generate_all_widgets()
                for filename, content in common_widgets.items():
                    file_path = widgets_path / filename
                    if not file_path.exists():
                        self.file_utils.write_file(file_path, content)
                        files_created.append(str(file_path))
            
            # Tests if enabled
            if self.generate_tests_var.get():
                test_path = Path(base_path) / "test" / "features" / feature_name
                helpers_path = Path(base_path) / "test" / "helpers"
                self.file_utils.create_test_structure(test_path)

                test_gen = TestGenerator(feature_name, self.entity_fields, sub_names)

                entity_test_file = test_path / "domain" / f"{feature_name}_entity_test.dart"
                model_test_file  = test_path / "data"   / f"{feature_name}_model_test.dart"
                repo_test_file   = test_path / "data"   / f"{feature_name}_repository_impl_test.dart"
                usecase_test_file = test_path / "domain" / f"get_{feature_name}_usecase_test.dart"
                fixture_file     = helpers_path / f"{feature_name}_fixture.dart"

                self.file_utils.write_file(entity_test_file,   test_gen.generate_entity_test())
                self.file_utils.write_file(model_test_file,    test_gen.generate_model_test())
                self.file_utils.write_file(repo_test_file,     test_gen.generate_repository_test())
                self.file_utils.write_file(usecase_test_file,  test_gen.generate_usecase_test())
                self.file_utils.write_file(fixture_file,       test_gen.generate_fixture())

                for f in [entity_test_file, model_test_file, repo_test_file,
                          usecase_test_file, fixture_file]:
                    files_created.append(str(f))
            
            # Save last path
            self.config_manager.save_last_path(base_path)
            
            # Show success message
            message = f"✅ Successfully generated {len(files_created)} files!\n\n"
            message += f"Feature: {feature_name}\n"
            message += f"Location: {feature_path}\n\n"
            message += "Next steps:\n"
            message += "1. Run: flutter pub get\n"
            
            if self.use_freezed_var.get():
                message += "2. Run: flutter pub run build_runner build --delete-conflicting-outputs\n"
                
            messagebox.showinfo("Success", message)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate files:\n{str(e)}")
            
    # ==================== Template Loaders ====================
    
    def load_auth_template(self):
        """Load authentication template"""
        self.feature_name_var.set("auth")
        self.entity_fields = [
            ("String", "id", False),
            ("String", "email", False),
            ("String", "name", False),
            ("String", "photoUrl", True),
            ("DateTime", "createdAt", False),
            ("bool", "isActive", False),
        ]
        self.update_fields_listbox()
        messagebox.showinfo("Template Loaded", "Authentication template loaded successfully")
        
    def load_product_template(self):
        """Load product catalog template"""
        self.feature_name_var.set("product")
        self.entity_fields = [
            ("String", "id", False),
            ("String", "name", False),
            ("String", "description", False),
            ("double", "price", False),
            ("String", "imageUrl", True),
            ("int", "stock", False),
            ("String", "category", False),
            ("DateTime", "createdAt", False),
        ]
        self.update_fields_listbox()
        messagebox.showinfo("Template Loaded", "Product template loaded successfully")
        
    def load_blog_template(self):
        """Load blog post template"""
        self.feature_name_var.set("blog_post")
        self.entity_fields = [
            ("String", "id", False),
            ("String", "title", False),
            ("String", "content", False),
            ("String", "authorId", False),
            ("String", "authorName", False),
            ("List<String>", "tags", False),
            ("DateTime", "publishedAt", False),
            ("int", "viewCount", False),
        ]
        self.update_fields_listbox()
        messagebox.showinfo("Template Loaded", "Blog post template loaded successfully")
        
    def load_order_template(self):
        """Load order management template"""
        self.feature_name_var.set("order")
        self.entity_fields = [
            ("String", "id", False),
            ("String", "userId", False),
            ("double", "totalAmount", False),
            ("String", "status", False),
            ("List<String>", "productIds", False),
            ("DateTime", "orderDate", False),
            ("String", "shippingAddress", False),
        ]
        self.update_fields_listbox()
        messagebox.showinfo("Template Loaded", "Order template loaded successfully")


def main():
    """Main entry point"""
    # Fix DPI awareness for crisp text on Windows
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)  # System DPI aware
    except:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except:
            pass
    
    root = tk.Tk()
    
    # Set default font for better readability
    default_font = ('Segoe UI', 10)
    root.option_add('*Font', default_font)
    root.option_add('*TkDefaultFont', default_font)
    
    app = FlutterCleanArchGenerator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
