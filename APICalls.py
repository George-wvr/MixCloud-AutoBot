# Mixcloud Auto Upload - API Calls
# Original Author: George Weaver
# Development commenced 26/12/2025
#
# File Last Updated 17/03/2026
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
import queues

# Constants
upload_url = "https://api.mixcloud.com/upload/?access_token="
me_url = "https://api.mixcloud.com/me/?access_token="

# Upload Show
def upload_show(audio_file_name, config_record_name, queue_item):
    try:
        auth_code = get_auth_code()
        if not auth_code:
            print("No Auth Code Found")
            alert_upload_error(queue_item)
            return False

        upload_config = get_record(config_record_name)
        if not upload_config:
            print("No Upload Config Found")
            alert_upload_error(queue_item)
            return False

        #Absolute Paths 
        show_path = paths.SHOWS_DIR / audio_file_name
        art_path = paths.ART_DIR / upload_config["picture"]

        # Checks
        if not show_path.exists():
            print("Audio File Not Found:", show_path)
            alert_upload_error(queue_item)
            return False
        if not art_path.exists():
            print("Artwork File Not Found:", art_path)
            alert_upload_error(queue_item)
            return False
        if upload_config["okToUpload"] != "True":
            print("Upload Not Permitted by Config")
            alert_upload_error(queue_item)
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

            if response.status_code == 200:
                queues.update_queue_item(queue_item, "status", "Uploaded")
                queues.deactivate_queue_item(queue_item)
                queues.update_next_upload_time()
                print("Upload Successful:", audio_file_name)
                return True
            
            else:
                print("Upload Failed with Status Code:", response.status_code)
                alert_upload_error(queue_item)
                return False
        
    except Exception as e:
        print("Error during upload:", str(e))
        alert_upload_error(queue_item)
        return False

def alert_upload_error(item):
    print("Upload Error for Queue Item:", item)
    queues.update_queue_item(item, "status", "Upload Failed")

# Get User Details
def get_user_details():
    try:
        auth_code = get_auth_code()
        if not auth_code:
            print("No Auth Code Found")
            return None

        url = me_url + auth_code
        response = requests.get(url)
        #print("User Details Response:", response.text)

        if response.status_code == 200:
            user_details = response.json()
            return user_details
        else:
            return False
        
    except Exception as e:
        print("Error retrieving user details:", str(e))
        return False