# Base image
FROM nvidia/cuda:11.8.0-cudnn8-runtime-ubuntu22.04

# Environment configuration
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV TF_FORCE_GPU_ALLOW_GROWTH=true

# Workspace
WORKDIR /workspace

# System dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3.10 \
    python3.10-dev \
    python3-pip \
    python-is-python3 \
    git \
    curl \
    wget \
    ca-certificates \
    build-essential \
    pkg-config \
    zip \
    unzip \
    libstdc++6 \
    libgomp1 \
    libglib2.0-0 \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Python package management
RUN python -m pip install --no-cache-dir \
    pip==24.3.1 \
    setuptools==75.6.0 \
    wheel==0.45.1

# Python dependencies
COPY requirements.txt .

RUN python -m pip install --no-cache-dir -r requirements.txt

# Verify dependencies
RUN python -m pip check

# Jupyter configuration
EXPOSE 8888

# Default command
CMD ["bash"]



# # Base image
# FROM python:3.10.20-slim-bookworm

# ENV DEBIAN_FRONTEND=noninteractive
# ENV PYTHONUNBUFFERED=1
# ENV PYTHONDONTWRITEBYTECODE=1


# # Workspace
# WORKDIR /workspace

# # System Dependancies
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     git \
#     curl \
#     wget \
#     build-essential \
#     pkg-config \
#     zip \
#     unzip \
#     libstdc++6 \
#     libgomp1 \
#     libglib2.0-0 \
#     libgl1 \
#     && rm -rf /var/lib/apt/lists/*

# # Python package management
# RUN python -m pip install --no-cache-dir \
#     pip==24.3.1 \
#     setuptools==75.6.0 \
#     wheel==0.45.1

# # Waymo Open Dataset
# RUN python -m pip install --no-cache-dir \
#     waymo-open-dataset-tf-2-11-0==1.6.1

# # Jupyter visualization
# RUN python -m pip install --no-cache-dir \
#     numpy==1.21.5 \
#     jupyterlab==4.2.5 \
#     ipykernel==6.29.5 \
#     ipywidgets==8.1.5 \
#     httpx==0.27.2 \
#     matplotlib==3.6.1 \
#     opencv-python-headless==4.7.0.72 \
#     Pillow==9.2.0 \
#     tqdm==4.66.5

# # General processing
# RUN python -m pip install --no-cache-dir \
#     numpy==1.21.5 \
#     pandas==1.5.3 \
#     PyYAML==6.0.2 \
#     requests==2.32.3 \ 
#     protobuf==3.19.6 \
#     google-auth==2.16.2 \
#     google-api-core==2.11.0 \
#     google-cloud-core==2.3.2 \
#     google-cloud-storage==2.7.0 \
#     googleapis-common-protos==1.56.4

# # Verify dependencies
# RUN python -m pip check

# # Jupyter configuration
# EXPOSE 8888

# # Default command
# CMD ["bash"]