"""
Global Variables
"""

###############################################################################
# General
###############################################################################
import os

PRJ_NAME = 'historical_download'
PRJ_CODE_ROOT_FOLDER_NAME = PRJ_NAME
DOT_ENV_PATH = os.path.dirname(os.path.realpath(__file__)) + '/../.env'

LOG_LEVEL = 'DEBUG'

DB_POOL_SIZE = 20

DOWNLOAD_CONSUMER_POOL_SIZE = 100
