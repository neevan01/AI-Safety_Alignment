#!/bin/bash
# Check if the environment exists and create it if it doesn't
if !conda env list | grep "align_env"; then
    conda create --name align_env python=3.10 -y
fi
conda activate align_env

# Install all dependencies from requirements.txt
pip install -r requirements.txt
