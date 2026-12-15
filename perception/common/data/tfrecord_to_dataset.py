#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
@File: tfrecord_to_dataset.py
@Author: Ralph Balita
@Date Created: 2026-12-11
@Date Last Modified: 2026-12-11

These functions handle the pipeline between TFRecords and tf.data.Dataset.
We will use the WOD defined dataset.proto protobuf to load perception data.
Each TFRecord represents an independent temporal sequence.
Frames within each TFRecord are loaded sequentially.
"""

import tensorflow as tf
from pathlib import Path
import glob
import os

from waymo_open_dataset.utils import range_image_utils
from waymo_open_dataset.utils import transform_utils
from waymo_open_dataset.utils import  frame_utils
from waymo_open_dataset import dataset_pb2

BASE_DIR = Path('data/waymo_open_dataset_v_1_4_3/individual_files')

def tfrecord_to_dataset(split: str) -> tf.data.Dataset:
    """ 
    Creates a dataset containing all data from each Frame
    Inputs:
    - split: choose 'training', 'testing', or 'validation'
    Returns:
    - Dataset ready to be mapped
    Assumes:
    - base directory for the downloaded tfrecords are same
    """
    split_dir = os.path.join(BASE_DIR, split)   # NOTE: get the subset of tfrecords
    split_tfrecords = sorted([                  # NOTE: get list of all tfrecords in that subdirectory
        os.path.join(split_dir, file) 
        for file in os.listdir(split_dir) 
        if file.endswith('.tfrecord')
    ])
    split_dataset = tf.data.TFRecordDataset(    # NOTE: set tf.data.dataset 
        filenames=split_tfrecords,              # NOTE: input list of all tfrecord filenames
        compression_type='',                    # NOTE: DO NOT CHANGE
        buffer_size=None,                       # TODO: May need to make this configurable input to func (def to None)
        num_parallel_reads=1,                   # TODO: May need to make this configurable input to func (def to None)
        name=(f'{split}_dataset')
    )
    return split_dataset

'''
Below are the extraction functions, which will be used when iterating through frames to pull frame data.
'''

def extract_frame_constants(frame: dataset_pb2.Frame):
    """
    Extracts frame.context, frame.timestamp_micros, frame.pose data
    Inputs:
    - frame: a single perception dataset frame
    Returns:
    - context, timestamp, and pose of the frame
    Assumes:
    - 
    """
    return None

def extract_frame_sensor_data(
        frame: dataset_pb2.Frame,
        LIDAR_ALL = False,
        LIDAR_TOP = False,
        CAMERA_ALL = False,
        CAMERA_LIDAR_TOP = False,
        CAMERA_LIDAR_ALL = False
    ):
    """
    Extracts frame.images or frame.lasers data 
    Inputs:
    - frame: a single perception dataset frame
    - sensor select, choose one
    Returns:
    - images or lasers sensor data
    Assumes:
    - sensor select
    """
    return None

def extract_frame_ground_truth(
        frame: dataset_pb2.Frame,
        camera_labels = False,
        laser_labels = False,
        projected_lidar_labels = False,
        no_label_zones = False
        ):
    """
    Extracts frame.camera_labels, frame.laser_labels, frame.projected_lidar_labels, frame.no_label_zones data
    Inputs:
    - frame: a single perception dataset frame
    - ground truth select, choose one
    Returns:
    - selected ground truth data
    Assumes:
    - 
    """
    return None

def extract_frame_map(
        frame: dataset_pb2.Frame,
        map_features = False,
        map_pose_offset = False
):
    """
    Extracts map frame.map_features, frame.map_pose_offset
    Inputs:
    - frame: a single perception dataset frame
    - map data select
    Returns:
    - selected map data
    Assumes:
    - 
    """
    return None
def main():

    return
    config = select(args.challenge, camera_calibrations=args.calibrations)
    dataset = build_dataset(args.files, config=config)

if __name__ == '__main__':

    training_data = tfrecord_to_dataset('training')
    print(training_data)
    print(training_data.element_spec)

    decoded_dataset = training_data.map(
        decode_frame,
        num_parallel_calls=tf.data.AUTOTUNE,
        deterministic=True,
    )

    selected_dataset = decoded_dataset.map(
        select_fields,
        num_parallel_calls=tf.data.AUTOTUNE,
        deterministic=True,
    )

    formatted_dataset = selected_dataset.flat_map(
        format_frame
    )

    preprocessed_dataset = formatted_dataset.map(
        preprocess,
        num_parallel_calls=tf.data.AUTOTUNE,
        deterministic=True,
    )

    validation_data = tfrecord_to_dataset('validation')
    print(validation_data)
    print(train_data.element_spec)

    test_data = tfrecord_to_dataset('testing')
    print(test_data)
    print(test_data.element_spec)

    
    BASE_DIR        = 'data/waymo_open_dataset_v_1_4_3/individual_files'
    training_dir    = os.path.join(BASE_DIR, 'training')
    validation_dir  = os.path.join(BASE_DIR, 'validation')
    testing_dir     = os.path.join(BASE_DIR, 'testing')

    print(f'total training TFRecords: {len(os.listdir(training_dir))}')
    print(f'total validation TFRecords: {len(os.listdir(validation_dir))}')
    print(f'total testing TFRecords: {len(os.listdir(testing_dir))}')

    training_tfrecords = sorted([
        os.path.join(training_dir, file) 
        for file in os.listdir(training_dir) 
        if file.endswith('.tfrecord')
    ])
    validation_tfrecords = sorted([
        os.path.join(validation_dir, file) 
        for file in os.listdir(validation_dir) 
        if file.endswith('.tfrecord')
    ])
    testing_tfrecords = sorted([
        os.path.join(testing_dir, file) 
        for file in os.listdir(testing_dir) 
        if file.endswith('.tfrecord')
    ])

    

    training_dataset = tf.data.TFRecordDataset(
        filenames=training_tfrecords,   # NOTE: 
        compression_type=None,          # NOTE: DO NOT CHANGE
        buffer_size=None,               # NOTE: 
        num_parallel_reads=None,        # NOTE: 
        name='training_dataset'         # NOTE: 
    )