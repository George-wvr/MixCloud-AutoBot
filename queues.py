# Mixcloud Auto Upload - Queue Management
# Original Author: George Weaver
# Development commenced 03/02/2026
#
# File Last Updated 04/02/2026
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
import paths
import json
import time
import utilities
import threading
import APICalls

# Get all queue items
def get_all_queue_items():
    queue_items = []
    for item in paths.ACTIVE_QUEUE_DIR.iterdir():
        if item.is_file() and item.suffix == ".txt":
            queue_items.append(item.name)
    return queue_items

# Read a specific queue item
def read_queue_item(item_name):
    item_path = paths.ACTIVE_QUEUE_DIR / item_name
    try:
        queue = open(item_path, "r")
        config = json.load(queue)
        return config
    except FileNotFoundError:
        return None
    
def create_queue_item(show_file, config):
    data = generate_queue_json(show_file, config)
    name = generate_queue_filename()  

    item_path = paths.ACTIVE_QUEUE_DIR / name
    with item_path.open("w") as f:
        json.dump(data, f)

# Create JSON
def generate_queue_json(show_file, config):
    queue_length = len(get_all_queue_items())

    #Calculate upload time
    cur_time = time.mktime(time.localtime())

    # If there are no current records set upload time to now
    if queue_length == 0:
        up_time = cur_time
    
    #If there are existing records set upload time to last time + delay time
    else:   
        last_time = float(read_queue_item(get_all_queue_items()[-1])["time"])
        delay = int(utilities.get_app_config()["uploadDelay"]) * 60
        up_time = last_time + delay
        
    data = {
        "file": show_file,
        "config": config,
        "time": up_time,
        "status": "Pending Upload"
    }

    return data

# Create queue item filename
def generate_queue_filename():
    length = len(get_all_queue_items())
    number=""
    if length > 0:
        last_number = (get_all_queue_items()[-1]).replace(".txt", "")
        val=False
        for ctr in last_number:
            if ctr != "0":
                number += ctr
                val=True
            elif ctr == "0" and val == True:
                number += ctr
    else:
        number = "0"
    number = int(number) + 1

    if number < 10:
        item_name = f"00{number}.txt"
    elif number < 100:  
        item_name = f"0{number}.txt"
    else:
        item_name = f"{number}.txt"
    return item_name

# Delete a queue item
def delete_queue_item(item_name):
    item_path = paths.ACTIVE_QUEUE_DIR / item_name
    try:
        item_path.unlink()
        return True
    except FileNotFoundError:
        return False

# Deactivate a queue item
def deactivate_queue_item(item_name):
    source_path = paths.ACTIVE_QUEUE_DIR / item_name
    dest_path = paths.INACTIVE_QUEUE_DIR / item_name
    try:
        source_path.rename(dest_path)
        return True
    except FileNotFoundError:
        return False

# Activate a queue item
def activate_queue_item(item_name): 
    source_path = paths.INACTIVE_QUEUE_DIR / item_name
    dest_path = paths.ACTIVE_QUEUE_DIR / item_name
    try:
        source_path.rename(dest_path)
        return True
    except FileNotFoundError:
        return False
    

# Update a queue item's scheduled time
def update_next_upload_time():
    cur_time = time.time()
    utilities.update_app_config("last_upload", cur_time)
    next_upload = cur_time + (int(utilities.get_app_config()["uploadDelay"]) * 60)
    update_queue_item(get_all_queue_items()[0], "time", next_upload)
    

def update_queue_item(item, param, value):
    config = read_queue_item(item)  
    if config == False:
        return False
    else:
        config[param] = value
        item_path = paths.ACTIVE_QUEUE_DIR / item
        with item_path.open("w") as f:
            json.dump(config, f)
        return True


# Queue Handler
def queue_handler():
    while True:
        print("Automatic Queue Handler Running...")
        queue_items = get_all_queue_items()
        cur_time = time.mktime(time.localtime())

        if queue_items:
            next_item = read_queue_item(queue_items[0])
            if next_item["time"] < cur_time:
                APICalls.upload_show(next_item["file"],next_item["config"], queue_items[0])
            else:
                print("Waiting for scheduled upload time.")
        else:
            print("No items in queue.")
        time.sleep(60)  # Check every minute

# Start the queue handler in a separate thread
#queue_thread = threading.Thread(target=queue_handler, daemon=True)
#queue_thread.start()
