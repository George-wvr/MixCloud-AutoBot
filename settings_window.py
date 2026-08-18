# Mixcloud Auto Upload - Settings Window
# Original Author: George Weaver
# Development commenced 18/08/2026
#
# File Last Updated 18/08/2026
# By: George Weaver
#
# For more information see:
#  * https://georgeweaver.uk/
#  * https://github.com/George-wvr
#
# AI Statement
# Arificial Inteligence (AI) has been used to help refine aspects of this code.
# It has not been used to directly write anything in this file.
# All code has been reviewed and tested by a human.
#
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#

#imports
import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path
from paths import APP_SETTINGS_FILE

# Path to the settings file

class SettingsWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent)
        self.window.title("App Settings")
        self.window.geometry("400x200")
        self.window.transient(parent)
        self.window.grab_set()

        # Load existing settings
        self.settings = self.load_settings()

        # Create the UI
        self.create_widgets()

    def load_settings(self):
        """Load settings from the file or return defaults."""
        try:
            with open(APP_SETTINGS_FILE, "r") as f:
                return json.loads(f.read())
        except (FileNotFoundError, json.JSONDecodeError):
            # Return default settings if file doesn't exist or is invalid
            return {
                "AuthCode": "",
                "uploadDelay": 15,
                "last_upload": 0.0
            }

    def save_settings(self):
        """Save settings to the file (excluding last_upload)."""
        # Only save AuthCode and uploadDelay
        save_data = {
            "AuthCode": self.settings["AuthCode"],
            "uploadDelay": self.settings["uploadDelay"],
            "last_upload": self.settings.get("last_upload", 0.0)  # Preserve existing last_upload
        }
        with open(APP_SETTINGS_FILE, "w") as f:
            json.dump(save_data, f, indent=4)
        messagebox.showinfo("Success", "Settings saved!")

    def create_widgets(self):
        """Create the settings form."""
        frame = ttk.Frame(self.window, padding="10")
        frame.pack(fill="both", expand=True)

        # AuthCode Field
        ttk.Label(frame, text="AuthCode:").grid(row=0, column=0, sticky="w", pady=5)
        self.auth_code_entry = ttk.Entry(frame, width=30)
        self.auth_code_entry.grid(row=0, column=1, sticky="ew", pady=5)
        self.auth_code_entry.insert(0, self.settings.get("AuthCode", ""))

        # Upload Delay Field
        ttk.Label(frame, text="Upload Delay (mins):").grid(row=1, column=0, sticky="w", pady=5)
        self.delay_entry = ttk.Entry(frame, width=10)
        self.delay_entry.grid(row=1, column=1, sticky="w", pady=5)
        self.delay_entry.insert(0, str(self.settings.get("uploadDelay", 15)))

        # Save Button
        ttk.Button(
            frame,
            text="Save Settings",
            command=self.on_save
        ).grid(row=3, column=1, sticky="e", pady=10)

        # Configure grid weights
        frame.columnconfigure(1, weight=1)

    def on_save(self):
        """Update settings and save to file."""
        self.settings.update({
            "AuthCode": self.auth_code_entry.get(),
            "uploadDelay": int(self.delay_entry.get() or 15)
        })
        self.save_settings()
        self.window.destroy()