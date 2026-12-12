#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__version__ = "1.0.0"
__author__ = "Ralph Balita"
__license__ = "MIT"

"""
@File: data_loader.py
@Author: Ralph Balita
@Date Created: 2026-10-26
@Date Last Modified: 2026-10-26

This utility downloads perception data from the Waymo Open Dataset
Google Cloud Storage bucket. The local directory structure mirrors
the structure of the Google Cloud Storage bucket. It will populate
the /data/ folder in the following way...

data/
data/waymo_open_dataset_v_1_4_3
data/waymo_open_dataset_v_1_4_3/individual_files
data/waymo_open_dataset_v_1_4_3/individual_files/training
data/waymo_open_dataset_v_1_4_3/individual_files/validation
data/waymo_open_dataset_v_1_4_3/individual_files/testing
data/waymo_open_dataset_v_1_4_3/individual_files/testing_3d_camera_only_detection
data/waymo_open_dataset_v_1_4_3/individual_files/domain_adaptation


Go to https://docs.cloud.google.com/sdk/docs/install-sdk
Download Google Cloud CLI

Go to https://waymo.com/open/download/
Authenticate, then run these commands in the terminal

> pip install google-auth google-cloud-storage
> gcloud auth application-default login
> gcloud storage buckets describe gs://waymo_open_dataset_v_1_4_3
> python perception/common/data/download_tfrecords.py 

"""

# Google GCS Download
from pathlib import Path
from google.cloud import storage

# Google GCS Authorization
import google.auth
from google.auth.transport.requests import Request

def authenticate_gcs():
    ''' Authentication process for GCS '''
    credentials, project_id = google.auth.default(                  # Get Google Cloud credentials
        scopes=["https://www.googleapis.com/auth/cloud-platform"]
    )                  
    if not credentials.valid:                                       # Refresh credentials if necessary
        credentials.refresh(Request())
    storage_client = storage.Client(                                # Initialize authenticated GCS client
        project=project_id, 
        credentials=credentials
    )                                

    return storage_client

def download_gcs_folder(storage_client, bucket_name, gcs_folder_prefix, local_dest_dir_prefix, max_files=None):

    ''' Download all TFRecords within the folder (training, validation, testing)'''
    bucket = storage_client.bucket(bucket_name)                         # Get bucket
    blobs = bucket.list_blobs(prefix=gcs_folder_prefix, delimiter="/")  # List files
    file_count = 0
    for blob in blobs:
        if (max_files is not None) and (file_count >= max_files):       # Only download max number of files
            break
        if (blob.name.endswith("/")):                                   # Only download TFRecords, not folders
            continue
        local_file_path = local_dest_dir_prefix / Path(blob.name)       # Preserve GCS directory structure
        if local_file_path.exists():                                    # Only download TFRecord iff it doesnt exist already
            print(f"Skipping (already exists): {blob.name}")
            file_count += 1
            continue
        local_file_path.parent.mkdir(parents=True, exist_ok=True)
        blob.download_to_filename(local_file_path)
        print(f"[{file_count}] Downloaded: {blob.name}")
        file_count += 1

    return file_count

if __name__ == "__main__":

    GCS_BUCKET = "waymo_open_dataset_v_1_4_3"                       # DO NOT CHANGE
    LOCAL_PATH_PREFIX = Path("data") / Path(GCS_BUCKET)             # Update to external drive if necessary TODO: Change the "data" to diff path
    MAX_FILES = 3                                                   # Update to 798 (training), 202 (validation), 150 (testing)
    ADD_TRAINING = True                                             # TODO: Update to False if needed
    ADD_VALIDATION = True                                           # TODO: Update to False if needed
    ADD_TESTING = True                                              # TODO: Update to False if needed
    ADD_TESTING_3D_CAMERA_ONLY = False                              # Update once you start doing 3D Camera Only

    storage_client = authenticate_gcs()

    if ADD_TRAINING:
        download_gcs_folder(storage_client, GCS_BUCKET,"individual_files/training/",LOCAL_PATH_PREFIX,MAX_FILES)
    if ADD_VALIDATION:
        download_gcs_folder(storage_client, GCS_BUCKET,"individual_files/validation/",LOCAL_PATH_PREFIX,MAX_FILES)
    if ADD_TESTING:
        download_gcs_folder(storage_client, GCS_BUCKET,"individual_files/testing/",LOCAL_PATH_PREFIX,MAX_FILES)
    if ADD_TESTING_3D_CAMERA_ONLY:
        download_gcs_folder(storage_client, GCS_BUCKET,"individual_files/testing_3d_camera_only_detection/", LOCAL_PATH_PREFIX,MAX_FILES)