# Waymo Open Dataset Challenges

This repository contains separate solutions and development environments for Waymo Open Dataset perception and motion challenges.
A modular pipeline for developing, training, evaluating, and generating submission across Waymo Open Dataset Challenges

## Getting started

### 1. Clone the repository

#### Command line

```bash
git clone https://github.com/ralbal/wod.git
cd wod
```

### 2. Setup Docker, Build Docker Image (Do once)

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) if it is not already installed.

Open Docker Desktop and the Docker engine must be running before building or starting a challenge environment.

Do once in VSCode Terminal:

```bash
docker build --platform linux/amd64 -t waymo-base:1.6.1 .
```

### 3. Download Dataset

Follow the instruction on the perception dataset execution file: [download_tfrecords.py](perception\common\data\download_tfrecords.py) 

### 4. Select a challenge

Choose a challenge from the tables below and open its README.

Do not create one shared Python virtual environment at the repository root. Each challenge maintains its own isolated Docker environment and dependencies.


## Challenges

Each challenge is treated as an independent project.
For this reason, setup and execution commands belong in the challenge-specific README rather than the root README.

### Perception challenges

| Year Introduced | Challenge | Status |
|---|---|---|
| 2020 | [2D Detection](perception/challenges/detection_2d/README.md) | Environment configured |
| 2020 | [2D Tracking](perception/challenges/tracking_2d/README.md) | Not started |
| 2020 | [3D Detection](perception/challenges/detection_3d/README.md) | Not started |
| 2020 | [3D Tracking](perception/challenges/tracking_3d/README.md) | Not started |
| 2020 | [Domain Adaptation](perception/challenges/domain_adaptation/README.md) | Not started |
| 2021 | [Real-time 2D Detection](perception/challenges/detection_2d_real_time/README.md) | Not started |
| 2021 | [Real-time 3D Detection](perception/challenges/detection_3d_real_time/README.md) | Not started |
| 2022 | [3D Camera-Only Detection](perception/challenges/detection_3d_camera_only/README.md) | Not started |
| 2022 | [3D Semantic Segmentation](perception/challenges/segmentation_3d_semantic/README.md) | Not started |
| 2022 | [Occupancy and Flow Prediction](perception/challenges/occupancy_flow_prediction/README.md) | Not started |
| 2023 | [2D Video Panoptic Segmentation](perception/challenges/segmentation_2d_video_panoptic/README.md) | Not started |
| 2023 | [Pose Estimation](perception/challenges/pose_estimation/README.md) | Not started |

### Standard challenge workflow

Although implementation details may differ, each challenge should generally follow this workflow:

1. Open the challenge directory.
2. Read the challenge README.
3. Build its Docker image.
4. Start its development container.
5. Verify its dependencies.
6. Prepare or download the required dataset.
7. Run preprocessing.
8. Train or execute the solution.
9. Evaluate the results.
10. Generate the challenge submission.