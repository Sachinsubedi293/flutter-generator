"""
Modern Theme for Tkinter GUI
Provides a modern, professional look and feel
"""

import tkinter as tk
from tkinter import ttk


class ModernTheme:
    """Modern theme configuration for the application"""
    
    # Color palette
    PRIMARY = "#6366F1"  # Indigo
    SECONDARY = "#10B981"  # Emerald
    BACKGROUND = "#F9FAFB"  # Gray 50
    SURFACE = "#FFFFFF"  # White
    TEXT_PRIMARY = "#111827"  # Gray 900
    TEXT_SECONDARY = "#6B7280"  # Gray 500
    BORDER = "#E5E7EB"  # Gray 200
    ERROR = "#EF4444"  # Red 500
    SUCCESS = "#10B981"  # Emerald 500
    
    def __init__(self, root):
        self.root = root
        self.style = ttk.Style()
    
    def apply(self):
        """Apply the modern theme"""
        # Set theme
        try:
            self.style.theme_use('clam')
        except:
            pass
        
        # Configure colors
        self.root.configure(bg=self.BACKGROUND)
        
        # Configure styles
        self._configure_frame()
        self._configure_label()
        self._configure_button()
        self._configure_entry()
        self._configure_combobox()
        self._configure_checkbutton()
        self._configure_labelframe()
        self._configure_notebook()
    
    def _configure_frame(self):
        """Configure frame style"""
        self.style.configure(
            'TFrame',
            background=self.BACKGROUND
        )
    
    def _configure_label(self):
        """Configure label style"""
        self.style.configure(
            'TLabel',
            background=self.BACKGROUND,
            foreground=self.TEXT_PRIMARY,
            font=('Segoe UI', 10)
        )
    
    def _configure_button(self):
        """Configure button styles"""
        # Default button
        self.style.configure(
            'TButton',
            background=self.SURFACE,
            foreground=self.TEXT_PRIMARY,
            bordercolor=self.BORDER,
            lightcolor=self.SURFACE,
            darkcolor=self.SURFACE,
            borderwidth=1,
            focuscolor='none',
            font=('Segoe UI', 10),
            padding=(15, 8)
        )
        
        self.style.map(
            'TButton',
            background=[('active', self.PRIMARY), ('pressed', self.PRIMARY)],
            foreground=[('active', self.SURFACE), ('pressed', self.SURFACE)]
        )
        
        # Accent button
        self.style.configure(
            'Accent.TButton',
            background=self.PRIMARY,
            foreground=self.SURFACE,
            bordercolor=self.PRIMARY,
            font=('Segoe UI', 11, 'bold'),
            padding=(20, 10)
        )
        
        self.style.map(
            'Accent.TButton',
            background=[('active', '#4F46E5'), ('pressed', '#4338CA')],
        )
    
    def _configure_entry(self):
        """Configure entry style"""
        self.style.configure(
            'TEntry',
            fieldbackground=self.SURFACE,
            background=self.SURFACE,
            foreground=self.TEXT_PRIMARY,
            bordercolor=self.BORDER,
            lightcolor=self.BORDER,
            darkcolor=self.BORDER,
            borderwidth=1,
            insertcolor=self.TEXT_PRIMARY,
            font=('Segoe UI', 10),
            padding=8
        )
        
        self.style.map(
            'TEntry',
            bordercolor=[('focus', self.PRIMARY)],
            lightcolor=[('focus', self.PRIMARY)],
            darkcolor=[('focus', self.PRIMARY)]
        )
    
    def _configure_combobox(self):
        """Configure combobox style"""
        self.style.configure(
            'TCombobox',
            fieldbackground=self.SURFACE,
            background=self.SURFACE,
            foreground=self.TEXT_PRIMARY,
            bordercolor=self.BORDER,
            arrowcolor=self.TEXT_PRIMARY,
            font=('Segoe UI', 10),
            padding=8
        )
        
        self.style.map(
            'TCombobox',
            fieldbackground=[('readonly', self.SURFACE)],
            selectbackground=[('readonly', self.SURFACE)],
            selectforeground=[('readonly', self.TEXT_PRIMARY)],
            bordercolor=[('focus', self.PRIMARY)]
        )
    
    def _configure_checkbutton(self):
        """Configure checkbutton style"""
        self.style.configure(
            'TCheckbutton',
            background=self.BACKGROUND,
            foreground=self.TEXT_PRIMARY,
            font=('Segoe UI', 10),
            padding=5
        )
        
        self.style.map(
            'TCheckbutton',
            background=[('active', self.BACKGROUND)]
        )
    
    def _configure_labelframe(self):
        """Configure labelframe style"""
        self.style.configure(
            'TLabelframe',
            background=self.BACKGROUND,
            bordercolor=self.BORDER,
            lightcolor=self.BORDER,
            darkcolor=self.BORDER,
            borderwidth=1,
            relief='solid'
        )
        
        self.style.configure(
            'TLabelframe.Label',
            background=self.BACKGROUND,
            foreground=self.TEXT_PRIMARY,
            font=('Segoe UI', 11, 'bold')
        )
    
    def _configure_notebook(self):
        """Configure notebook (tabs) style"""
        self.style.configure(
            'TNotebook',
            background=self.BACKGROUND,
            bordercolor=self.BORDER,
            lightcolor=self.BORDER,
            darkcolor=self.BORDER,
            borderwidth=1
        )
        
        self.style.configure(
            'TNotebook.Tab',
            background=self.SURFACE,
            foreground=self.TEXT_SECONDARY,
            bordercolor=self.BORDER,
            lightcolor=self.BORDER,
            padding=(20, 10),
            font=('Segoe UI', 10, 'bold')
        )
        
        self.style.map(
            'TNotebook.Tab',
            background=[('selected', self.BACKGROUND)],
            foreground=[('selected', self.PRIMARY)],
            expand=[('selected', [1, 1, 1, 0])]
        )
