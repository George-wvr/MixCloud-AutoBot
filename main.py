# Mixcloud Auto Upload - Main Script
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
from setup import setup_folders, get_auth_code
from APICalls import upload_show
from test_get_records import get_record
from utilities import *

# Constants

# Variables

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ Pre Load Checks ~~~~~~~~~~~~~~~~~~~~~~~~~~

# Check that the file structure is configured
folder_setup = setup_folders()
if folder_setup == False:
    print("Failed to confirm or create required folders")

# Check for a present Authorisation code
authcode = get_auth_code()
if authcode == False:
    print("Failed to read authorisation code")



# Get list of files to upload
os.chdir("Shows")
shows = os.listdir()

for show in shows:
    configuration = ""
    #Compare file against config regular expressions
    os.chdir(installed_dir())
    os.chdir("TestRecords")
    records = os.listdir()

    for record in records:
        config = get_record(record)
        regEx = config["regEx"]

        if regEx in show:
            configuration = record

    print(show, "," , configuration)
    if configuration != "":
        print("Uploading")
        upload_show(show, configuration)
    else:
        print("Not Uploading")
