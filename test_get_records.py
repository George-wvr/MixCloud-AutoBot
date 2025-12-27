# Mixcloud Auto Upload - Get Test Records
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
import json
from utilities import *

def get_record(record_name):
    record_location = installed_dir() + "\\TestRecords\\"

    os.chdir(record_location)

    record = open(record_name, "r")
    config = record.read()
    config = json.loads(config)

    return config

    


