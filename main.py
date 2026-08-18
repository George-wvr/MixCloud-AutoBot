# Mixcloud Auto Upload - Main Script
# Original Author: George Weaver
# Development commenced 26/12/2025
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

# Library Import
import os
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from setup import ensure_folders, get_auth_code
from APICalls import upload_show
from utilities import *
import paths
import queues
import shutil
from settings_window import SettingsWindow
import time

# Constants

# Variables

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ Pre Load Checks ~~~~~~~~~~~~~~~~~~~~~~~~~~
def app_setup():
    progress["value"] = 25
    folder_setup = ensure_folders()
    if folder_setup == False:
        alert.config(text = "Failed to confirm or create required folders")
    else:
        progress["value"] = 50

    authcode = get_auth_code()
    if authcode == False:
        alert.config(text = "Failed to read authorisation code")
    else:
        progress["value"] = 100
        root.destroy()

#Setup GUI
root = tk.Tk()
root.title("Mixcloud Auto Upload Startup")
root.geometry("400x100")

progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress.pack(pady=20)
alert = ttk.Label(root)
alert.pack()
tk.Button(root, text="Quit", command=root.destroy).pack()


root.after_idle(app_setup)
root.mainloop()


def manual_upload():
    shows_dir = paths.SHOWS_DIR 
    record_configs_dir = paths.SHOW_CONFIG_DIR   

    # Get all show files (audio only)
    show_files = [f for f in os.listdir(shows_dir) if os.path.isfile(os.path.join(shows_dir, f)) and f.lower().endswith(('.mp3'))]

    # Load all Config Records regEX
    config_records = {}
    for record_file in record_configs_dir.iterdir():
        if record_file.is_file() and record_file.suffix == ".txt":
            config = get_record(record_file.name)
            if config:
                config_records[record_file.name] = config["regEx"]

    # Iterate through show files and match with config records
    for show in show_files:
        matched_config = None
        for config in config_records:
            if config_records[config] in show:
                matched_config = config
                break

        if matched_config:
            print(f"Adding {show} to queue with config {matched_config}")
            queues.create_queue_item(show, matched_config)
            update_queue_display()
            #upload_show(show, matched_config)
        else:
            print(f"No matching config found for {show}, skipping upload.")

def add_files():
    files = filedialog.askopenfilenames(title="Select Files to Add")
    if not files:
        return  # User cancelled

    for file in files:
        # Copy file to show_path
        dest = paths.SHOWS_DIR / Path(file).name  # Use Path for cross-platform compatibility
        shutil.copy2(file, dest)
        print(f"Copied: {file} -> {dest}")


def update_queue_display():
    # Clear existing items
    for item in queue_tree.get_children():
        queue_tree.delete(item)

    # Load queue files
    queue_files = Path(paths.ACTIVE_QUEUE_DIR).glob("*.txt")
    for queue_file in queue_files:
        with open(queue_file, "r") as f:
            try:
                queue_item = json.loads(f.read())
                queue_tree.insert("", "end", values=(
                    queue_item["file"],
                    queue_item["config"],
                    time.strftime('%H:%M:%S', time.gmtime(queue_item["time"])),
                    queue_item["status"]
                ))
            except json.JSONDecodeError:
                print(f"Error parsing {queue_file}")

# Main Application GUI
root = tk.Tk()
root.title("Mixcloud Auto Upload")
root.geometry("800x600")

# Top Menu
menu = tk.Menu(root)
root.config(menu=menu)
filemenu = tk.Menu(menu)
menu.add_cascade(label='File', menu=filemenu)
filemenu.add_command(label='Help')
filemenu.add_separator()
filemenu.add_command(label='Exit', command=root.quit)
menu.add_command(label='Settings', command=lambda: SettingsWindow(root))

# Options Bar
options_bar = tk.Frame(root, width=400, height=100, bg="lightgrey")
options_bar.pack(padx=10, pady=10, fill="x")
options_bar.pack_propagate(False)

def create_config():
    # Logic to open a config form
    print("Opening config form...")

# Buttons
add_files_btn = tk.Button(options_bar, text="Add Files", command=add_files)
upload_all_btn = tk.Button(options_bar, text="Upload All", command=manual_upload)
config_btn = tk.Button(options_bar, text="Create Configuration Records", command=create_config)

options_bar.grid_columnconfigure(0, weight=1)
options_bar.grid_columnconfigure(1, weight=1)

add_files_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
upload_all_btn.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
config_btn.grid(row=1, column=0, padx=5, pady=5, sticky="ew", columnspan=2)

# Queue (Treeview)
queue_frame = tk.Frame(root, width=800, height=300, bg="lightgrey")
queue_frame.pack(padx=10, pady=10, fill="x")
queue_frame.pack_propagate(False)

queue_label = tk.Label(queue_frame, text="Upload Queue")
queue_label.pack(pady=5)

# Treeview columns
columns = ("File", "Config", "Time", "Status")
queue_tree = ttk.Treeview(queue_frame, columns=columns, show="headings", height=10)

# Configure column headings
for col in columns:
    queue_tree.heading(col, text=col)
    queue_tree.column(col, width=150, anchor="w")

queue_tree.pack(fill="both", expand=True, padx=5, pady=5)

# Load and display the queue on startup
update_queue_display()

root.mainloop()