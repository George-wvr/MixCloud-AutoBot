# Mixcloud Auto Upload - Application Setup
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 27/12/2025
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
import utilities
from utilities import *


def setup_folders():
    try:
        #Variables
        installed_dir = utilities.installed_dir()

        # Constants
        show_folder = installed_dir + "/Shows"
        media_folder = installed_dir + "/Media"
        active_queue_folder = installed_dir +"/Queues/Active"
        inactive_queue_folder = installed_dir +"/Queues/Inactive"

        #Checking folder presence and creating missing folders
        show_path = os.access(show_folder, os.F_OK)
        media_path = os.access(media_folder, os.F_OK)
        a_queue_path = os.access(active_queue_folder, os.F_OK)
        i_queue_path = os.access(inactive_queue_folder, os.F_OK)

        if show_path == False:
            os.mkdir(show_folder)

        if media_path == False:
            os.mkdir(media_folder)

        if a_queue_path == False:
            os.mkdir(active_queue_folder)
            
        if i_queue_path == False:
            os.mkdir(inactive_queue_folder)
        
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

print(setup_folders())