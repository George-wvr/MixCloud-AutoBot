# Mixcloud Auto Upload - Utilities
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 04/02/2026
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
# Library
import os
import json
import paths
from pathlib import Path

# Application Configuration file reader
def get_app_config():
    try:
        with paths.APP_SETTINGS_FILE.open("r") as f:
            return json.load(f)

    except:
        return False
    
def get_auth_code():
    config = get_app_config()
    if config == False:
        return False
    else:
        return config.get("AuthCode", False)
    
def update_app_config(param, value):
    config = get_app_config()
    if config == False:
        return False
    else:
        config[param] = value
        with paths.APP_SETTINGS_FILE.open("w") as f:
            json.dump(config, f)
        return True
    
# File Handeling

def get_record(record_name):
    record_path = paths.SHOW_CONFIG_DIR / record_name

    record = open(record_path, "r")
    config = json.load(record)

    return config

# Track Name Formatter
def format_track_name(file_name, name_from_config):
    show_name = name_from_config
    if "[DATE]" in name_from_config:
        year = file_name[2:4]
        month = file_name[4:6]
        day = file_name[6:8]
        date_str = f"{day}/{month}/{year}"
        show_name = show_name.replace("[DATE]", date_str)

    return show_name
