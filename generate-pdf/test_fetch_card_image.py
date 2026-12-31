import requests
import os
import pathlib
import pandas
import json
import argparse
import sys

import src.pdf.fetch_card_image as fci
import global_var as gvar

card_info = ["Negate"]
print(card_info)

gvar.custom_dir="/home/jacopopela/.priceCsv/"

fci.fetch_card_image(card_info)
