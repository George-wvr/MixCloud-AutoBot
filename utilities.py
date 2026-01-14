# Mixcloud Auto Upload - Utilities
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 14/01/2026
# By: George Weaver
#
# For more information see:
#  * https://george-weaver.odoo.com/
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
    
# File Handeling

def get_record(record_name):
    record_path = paths.CONFIG_DIR / record_name
    print(record_path)

    record = open(record_path, "r")
    config = json.load(record)

    return config
