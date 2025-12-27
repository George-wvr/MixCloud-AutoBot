# Mixcloud Auto Upload - Application Setup
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 26/12/2025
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
import os
from utilities import *


def setup_folders():
    try:
        #Variables
        current_dir = os.getcwd()

        # Constants
        show_folder = current_dir + "/Shows"
        media_folder = current_dir + "/Media"

        #Checking folder presence and creating missing folders
        show_path = os.access(show_folder, os.F_OK)
        media_path = os.access(media_folder, os.F_OK)

        if show_path == False:
            os.mkdir(show_folder)
        if media_path == False:
            os.mkdir(media_folder)
        
        return True
    except:

        return False

def get_auth_code():
    try:
        os.chdir(installed_dir())
        f = open("authCode.txt", "r")
        code = f.readline()
        return(code)
    except:
        return False
