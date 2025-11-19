import os
import sys
import logging
from logging.handlers import RotatingFileHandler
import shutil
import datetime



#Configration edit only this
base_Dir=r"C:\Users\Enlighta\PycharmProjects\S3_file_uploader"
file_pattern=".txt"
logfile_name="test.log"
#---------------------
time=datetime.datetime.now().strftime("%Y%m%d%H%M%S")

#Check bas dir exist or not
if not os.path.isdir(base_Dir):
    sys.exit("Base Directory Does Not Exist")

#Crate path of following folders files,processed,unprocessed,log
input_files=os.path.join(base_Dir,"input_files")
processed=os.path.join(base_Dir,"processed")
unprocessed=os.path.join(base_Dir,"unprocessed")
logs=os.path.join(base_Dir,"logs")

#check of folder exist if not creating

def sub_folder_creation():
    for folder in input_files, processed, unprocessed, logs:
        if not os.path.isdir(folder):
            try:
                os.makedirs(folder)
            except OSError as e:
                sys.exit(f"Error Creating: {folder} \nError: {e}")
sub_folder_creation()

#logfile_setup
logger = logging.getLogger("test_s3file_upload")
logger.setLevel(logging.INFO)
logfile=os.path.join(logs,logfile_name)
handler=RotatingFileHandler(logfile,maxBytes=1*1024*1024,backupCount=5)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

#moved unporcessed files to the unprocessed directory
def unproceed(filename):
    try:
        name,ext=os.path.splitext(filename)
        newname=f"{name}{time}{ext}"
        newpath=os.path.join(unprocessed,newname)
        shutil.move(os.path.join(input_files, filename), newpath)
        logger.info(f"Moved {file_path} to {newpath}")
    except Exception as e:
        logger.error(f"Error Moving {file_path} to {unprocessed}")

#move processed file to the processed directory
def process(filename):
    try:
        name,ext=os.path.splitext(filename)
        newname=f"{name}{time}{ext}"
        newpath=os.path.join(processed,newname)
        shutil.move(os.path.join(input_files,filename),newpath)
    except Exception as e:
        logger.error(f"Error Moving {file_path} to {processed}")

def process_file(filepath):
    return True


logger.info("Started Processing Files")
#getting files into the list
f=[os.path.join(input_files,files) for files in os.listdir(input_files) if files.endswith(file_pattern)]

if len(f)==0:
    logger.warning("No files Found")
else:
    logger.info(f"There are {len(f)} files in this directory")
    f.sort(key=os.path.getmtime)
    counter=1
    for file_path in f:
        basename=os.path.basename(file_path)
        logger.info(f"Processing {counter}/{len(f)} : file:{basename}")
        if process_file(file_path):
            process(basename)
            logger.info(f"Finished Processing {counter}/{len(f)} : file:{basename}")
            counter += 1

        else:
            unproceed(basename)
            logger.error(f"Failed Processing {counter}/{len(f)} : file:{basename}")
            counter += 1



logger.info("Completed Processing Files")












