import requests
import os
import pathlib
import pandas
import json

import src.exceptions as expt
import src.log_msg as logMsg
import global_var as gvar

# database_url = "https://api.scryfall.com"

def fetch_card_image(card_info, card_set=None):

    headers = {
        "User-Agent": "MagicScript/1.0 (jacopo.pela@libero.it)",
        "Accept": "application/json;q=0.9,*/*;q=0.8",
    }

    card_name = card_info[0]

    #print(f"\n--- {card_name} ---\n")
    if card_name == None or card_name == "":
        raise expt.InternalException("Unable to determine card name")

    logMsg.loggin_messages(f"...Retriving {card_name} card image")
    if card_set == None:
        #print(gvar.database_url + "/cards/named?exact=" + card_name)
        params = {"exact": card_name}
        card_json = requests.get(gvar.database_url + "/cards/named", params=params, headers=headers, timeout=10)
        #card_json = requests.get(gvar.database_url + "/cards/named?exact=" + card_name)

    #print(card_json)
    if card_json.status_code == 200:
        card_url = card_json.json()["image_uris"]["normal"]

        response = requests.get(card_url, headers=headers, timeout=15)
        #print(gvar.custom_dir + "images/card_tmp/" + card_name.lower().replace(" ", "_", card_name.count("")) + "_image.jpg")
        check_dir_images()
        with open(
            gvar.custom_dir + "images/card_tmp/" + card_name.lower().replace(" ", "_", card_name.count("")) + "_image.jpg", "wb"
        ) as f:
            None
            f.write(response.content)
    else:
        if card_set == None:

            params = {"fuzzy": card_name}
            headers = {
                "User-Agent": "MagicScript/1.0 (jacopo.pela@libero.it)",
                "Accept": "application/json;q=0.9,*/*;q=0.8",
            }
            card_json = requests.get(gvar.database_url + "/cards/named", params=params, headers=headers, timeout=10)

"""
Remove all temporry file from image directory
"""
def cleanup():
    import shutil, glob
    logMsg.loggin_messages(f"clean up image directory...")
    images_dir = pathlib.Path(gvar.custom_dir) / "images"
    card_tmp_dir = images_dir / "card_tmp"

    if card_tmp_dir.exists():
        shutil.rmtree(card_tmp_dir)

    # Rimuove i PNG nella cartella images
    for f in glob.glob(str(images_dir / "*.png")):
        os.remove(f)

    logMsg.loggin_messages("... directory cleaned up")
"""
Check if the directory that will hold the tmp card images exist
If it doesn't the method will create the images/card_tmp dir
"""
def check_dir_images():
    if os.path.exists(gvar.custom_dir + "images/card_tmp/"):
        return True
    else:
        os.mkdir(gvar.custom_dir + "images/card_tmp/")
        return False
