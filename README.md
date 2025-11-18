# s3fileuploader
This script is designed to simplify and automate the process of uploading files to Amazon S3. To begin, you only need to create a base directory on your system and update the script with the path to this directory. Once configured, the script automatically generates four essential subfolders: input_files, processed, unprocessed, and logs.

You simply place any file you want to upload into the input_files folder. After running the script, it will attempt to upload the file to the specified S3 bucket. If the upload is successful, the script moves the file to the processed folder for record-keeping. If the upload fails for any reason, the file is moved to the unprocessed folder so you can review and retry later.

In addition to handling and organizing files, the script also creates detailed logs within the logs folder. These logs help you monitor the upload process, track errors, and maintain a history of all operations. This makes troubleshooting easier and ensures you have complete visibility into which files were processed, which failed, and why.

Overall, this script streamlines S3 uploads, keeps your file workflow organized, and provides clear tracking through automatic logging.
