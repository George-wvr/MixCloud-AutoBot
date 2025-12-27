# Mixcloud Auto Upload - API Calls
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
import requests
import os
from setup import get_auth_code
from test_get_records import get_record
from utilities import *

# Constants
upload_url = "https://api.mixcloud.com/upload/?access_token="

# Upload Show
def upload_show(audio_file_name, config_record_name):

    # Constants
    show_path = "Shows/" + audio_file_name
    auth_code = get_auth_code()
    upload_config = get_record(config_record_name)
    print(upload_config)
    art_path = "Media/" +upload_config["picture"]


    url = "https://api.mixcloud.com/upload/?access_token=" + auth_code
    upload_params = {"name": upload_config["name"], "unlisted": upload_config["unlisted"]}
    os.chdir(installed_dir())
    upload_files = {"mp3": open(show_path, "rb"), "picture":open(art_path, "rb")}
    
    if upload_config["okToUpload"] == "True":
        request = requests.post(url, data = upload_params, files=upload_files)
        print(request.text)

    print(upload_files)
    print(upload_params)
