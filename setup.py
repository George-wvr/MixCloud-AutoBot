# Mixcloud Auto Upload - Application Setup
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 17/03/2026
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
from utilities import *
import paths
from pathlib import Path
import tkinter as tk
from tkinter import ttk
import APICalls

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")

# Setup Controler
def setup_controler(progress, alert, root):
    progress["value"] = 25

    if ensure_folders() == False:
        alert.config(text = "Failed to confirm or create required folders")
    else:
        progress["value"] = 50

    if auth_pres(root) == False:
        alert.config(text = "Failed to read authorisation code")
    else:
        progress["value"] = 100
        #root.destroy()

# Check for and create required folders
def ensure_folders():
    # Required Directories
    requrired_dirs: list[Path] = [
        paths.MEDIA_DIR,
        paths.SHOWS_DIR,
        paths.ART_DIR,
        paths.CONFIG_DIR,
        paths.QUEUE_DIR,
        paths.ACTIVE_QUEUE_DIR,
        paths.INACTIVE_QUEUE_DIR
    ]

    try:
        for directory in requrired_dirs:
            directory.mkdir(parents=True, exist_ok=True)
        return True
    
    except:
        return False

# Check for presence of authorisation code, if not present ask user to input it and save it to the application settings file
def auth_pres(root):
    try:
        config = get_app_config()
        auth_code = config.get("AuthCode", False)

        valid_auth = False

        if auth_code == False or auth_code == "" or auth_code == None:
            auth_pres = False   
        else:
            auth_pres = True

        while valid_auth == False:  
            if auth_pres: #If the auth code is present, check if it is valid by making a test API call
                try:
                    valid = APICalls.get_user_details()
                    if not valid:
                        valid_auth = False
                        auth_pres = False
                        print("Auth Code Invalid")
                    else:
                        valid_auth = True
                        print("Auth Code Validated")
                except:
                    valid_auth = False
                    auth_pres = False  
                    print("Error validating auth code, will prompt for new code")
        
            if not auth_pres: #If the auth code is not present or invalid, prompt the user to input it
                auth_code = popup(root,"input", "No Auth Code found", "No Auth Code is found. Please enter your Mixcloud API authorisation code:", "Visit georgeweaver.uk for information on how to obtain an auth code.")
                update_app_config("AuthCode", auth_code)
                auth_pres = True 

        return True
        
    except:
        return False
    
# Popup message to take an input

def popup(root, type, popup_title, message, help_text, button_text = "Submit"):
    popup = tk.Toplevel(root)
    popup.title(popup_title)
    center_window(popup, 450, 100)

    label = ttk.Label(popup, text=message)
    label.pack()

    userInput = tk.StringVar()
    result = None

    def on_submit():
        nonlocal result
        result = userInput.get()
        popup.destroy()

    if type == "input": 
        input_box = tk.Entry(popup, width=50 , textvariable=userInput)
        input_box.pack()

    submitButton = ttk.Button(popup, text=button_text, command = on_submit)
    submitButton.pack()

    help_text = ttk.Label(popup, text=help_text)
    help_text.pack()

    popup.grab_set()
    root.wait_window(popup)
    return result

#------------- Setup GUI ------------
def setup_gui():
    #Setup GUI
    root = tk.Tk()
    root.title("Mixcloud Auto Upload Startup")
    root.geometry("400x100")

    progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
    progress.pack(pady=20)
    alert = ttk.Label(root)
    alert.pack()
    tk.Button(root, text="Quit", command=root.destroy).pack()


    root.after(100, lambda: setup_controler(progress, alert, root))
    root.mainloop()

setup_gui()