# Mixcloud Auto Upload - Paths
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 01/02/2026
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

import sys
from pathlib import Path

# Determine application directory

if getattr(sys, 'frozen', False):
    APP_DIR = Path(sys.executable).parent
else:
    APP_DIR = Path(__file__).resolve().parent

# Define important paths

MEDIA_DIR = APP_DIR / "Media"
SHOWS_DIR = MEDIA_DIR / "Shows"
ART_DIR = MEDIA_DIR / "Artwork"
CONFIG_DIR = APP_DIR / "Config"
SHOW_CONFIG_DIR = CONFIG_DIR / "showConfig"
QUEUE_DIR = APP_DIR / "Queue"
ACTIVE_QUEUE_DIR = QUEUE_DIR / "Active"
INACTIVE_QUEUE_DIR = QUEUE_DIR / "Inactive" 
APP_SETTINGS_FILE = CONFIG_DIR / "applicationSettings.txt"
