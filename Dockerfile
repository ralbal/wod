
# Base image
FROM nvidia/cuda:11.8.0-cudnn8-devel-ubuntu22.04

# Environment configuration
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV TF_FORCE_GPU_ALLOW_GROWTH=true

# CUDA and XLA configuration
ENV CUDA_HOME=/usr/local/cuda
ENV PATH="${CUDA_HOME}/bin:${PATH}"
ENV XLA_FLAGS="--xla_gpu_cuda_data_dir=/usr/local/cuda"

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

# Verify Python dependencies
RUN python -m pip check

# Verify CUDA compiler tools
RUN ptxas --version && \
    nvcc --version && \
    test -f /usr/local/cuda/nvvm/libdevice/libdevice.10.bc

# Jupyter configuration
EXPOSE 8888

# Default command
CMD ["bash"]
