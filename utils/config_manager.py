"""
Configuration Manager
Handles saving and loading of user preferences and last used paths
"""

import os
import json
from pathlib import Path
from typing import Optional


class ConfigManager:
    """Manages application configuration and user preferences"""
    
    CONFIG_FILE = "generator_config.json"
    
    def __init__(self):
        self.config_path = Path(__file__).parent.parent / self.CONFIG_FILE
        self.config = self._load_config()
    
    def _load_config(self) -> dict:
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}
    
    def _save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"Failed to save config: {e}")
    
    def get_last_path(self) -> str:
        """Get the last used project path"""
        return self.config.get('last_path', '')
    
    def save_last_path(self, path: str):
        """Save the last used project path"""
        self.config['last_path'] = path
        self._save_config()
    
    def get_recent_projects(self, limit: int = 10) -> list:
        """Get list of recent projects"""
        return self.config.get('recent_projects', [])[:limit]
    
    def add_recent_project(self, path: str, feature_name: str):
        """Add a project to recent list"""
        recent = self.config.get('recent_projects', [])
        
        # Remove if already exists
        recent = [r for r in recent if r['path'] != path]
        
        # Add to front
        recent.insert(0, {'path': path, 'feature': feature_name})
        
        # Keep only last 10
        self.config['recent_projects'] = recent[:10]
        self._save_config()
