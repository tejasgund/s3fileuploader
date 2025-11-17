import os
import sys
import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
#import boto3


#Configration edit only this
base_Dir=r"C:\Users\Enlighta\PycharmProjects\S3_file_uploader"
s3_bucket="tejas-test-demo"
file_pattern=".txt"

#Check bas dir exist or not
if not os.path.isdir(base_Dir):
    sys.exit("Base Directory Does Not Exist")

#Crate path of following folders files,processed,unprocessed,log
input_files=os.path.join(base_Dir,"input_files")
processed=os.path.join(base_Dir,"processed")
unprocessed=os.path.join(base_Dir,"unprocessed")
logs=os.path.join(base_Dir,"logs")

#check of folder exist if not creating
for folder in input_files,processed,unprocessed,logs:
    if not os.path.isdir(folder):
        try:
            os.makedirs(folder)
        except OSError as e:
            sys.exit(f"Error Creating: {folder} \nError: {e}")

#logfile_setup
logger = logging.getLogger("test_s3file_upload")
logger.setLevel(logging.INFO)
logfile=os.path.join(logs,"s3_uploader.log")
handler=RotatingFileHandler(logfile,maxBytes=1*1024*1024,backupCount=5)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

logger.info("Started Uploading Files")
f=[os.path.join(input_files,files) for files in os.listdir(input_files) if files.endswith(file_pattern)]
if len(f)==0:
    logger.error("No files Found")
else:
    logger.info(f"There are {len(f)} files in this directory")
    for file_path in f:
        print(file_path)






