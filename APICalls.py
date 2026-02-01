# Mixcloud Auto Upload - API Calls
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

# Library Import
from pathlib import Path
import requests
import paths
from utilities import get_auth_code, get_record, format_track_name

# Constants
upload_url = "https://api.mixcloud.com/upload/?access_token="

# Upload Show
def upload_show(audio_file_name, config_record_name):
    try:
        auth_code = get_auth_code()
        if not auth_code:
            print("No Auth Code Found")
            return False

        upload_config = get_record(config_record_name)
        if not upload_config:
            print("No Upload Config Found")
            return False

        #Absolute Paths 
        show_path = paths.SHOWS_DIR / audio_file_name
        art_path = paths.ART_DIR / upload_config["picture"]

        # Checks
        if not show_path.exists():
            print("Audio File Not Found:", show_path)
            return False
        if not art_path.exists():
            print("Artwork File Not Found:", art_path)
            return False
        if upload_config["okToUpload"] != "True":
            print("Upload Not Permitted by Config")
            return False
        
        #Parameters
        upload_params = {
            "name": format_track_name(audio_file_name, upload_config["name"]),
            "unlisted": upload_config["unlisted"]
        }

        #File Upload
        with show_path.open("rb") as audio_file, art_path.open("rb") as art_file:
            upload_files = {
                "mp3": audio_file,
                "picture": art_file
            }

            url = upload_url + auth_code

            response = requests.post(
                url,
                data=upload_params,
                files=upload_files
            )
            #print("Upload Response:", response.text)
            return True
        
    except Exception as e:
        print("Error during upload:", str(e))
        return False
