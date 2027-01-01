import os
import pandas
import calendar
from datetime import date
import mysql.connector

import src.exceptions as expt
import src.log_msg as logMsg
import global_var as global_var

"""
Check if the minimum configuration for the database are been passed to the python script
First check the environment variables for 'DATABASE_' config var, if they are not configured
chek if some config have been passed on the config file
"""

def check_database_config():
    env_var_name = ['NAME', 'USERNAME', 'PASSWORD', 'PORT', 'ENDPOINT']
    logMsg.loggin_messages("Check database configuration")
    check_database_env_var = True

    for elem in env_var_name:
        #print(f'DATABASE_{elem}: {os.getenv('DATABASE_' + elem)}')
        if os.getenv('DATABASE_' + elem) is None:
            logMsg.loggin_messages(f'env var DATABASE_{elem} not found on local env', log_level='WARNING')
        check_database_env_var = check_database_env_var and (os.getenv('DATABASE_' + elem) is not None)
    return True
