# Mixcloud Auto Upload - Application Setup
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

# Library Import
from utilities import *
import paths
from pathlib import Path

# Check for and create required folders
def setup_folders():
    try:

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
        
        for directory in requrired_dirs:
            if not directory.exists():
                directory.mkdir(parents=True, exist_ok=True)
        
        return True
    
    except:

        return False

def auth_pres():
    try:
        pres = get_auth_code()
        if pres != False:
            return True
        else:
            return False
        
    except:
        return False
