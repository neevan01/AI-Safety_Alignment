**Purpose:** This repository serves as the foundational, robust Machine Learning environment setup for the entire 7-month AI Safety and Alignment portfolio. It confirms that all core dependencies (PyTorch, Transformers, scikit-learn) are correctly installed and functional before moving to complex research code.

**Status:** Setup Complete / Verified

## 🚀 Setup Instructions

This repository is designed for reproducibility using a dedicated Conda environment.

### Prerequisites

You must have **Conda** or **Miniconda** installed on your system.

### 1. Clone the Repository

git clone [YOUR_REPO_URL]
cd repo_01_environment_check

### 2. Run the Environment Setup Script

Execute the provided script to automatically create and activate the `align_env` environment and install all necessary dependencies from `requirements.txt`.

chmod +x setup_environment.sh # Ensure the script is executable
./setup_environment.sh

**Note:** This script ensures that if the environment doesn't exist, it creates it with Python 3.10, and then installs all dependencies via `pip install -r requirements.txt`.

---

## ✅ Verification

After the setup script runs successfully, the environment should be active. Run the verification script to confirm all core libraries are functional.

### Run the Verification Script

python verify_install.py

### Expected Output

The output should confirm the version numbers for PyTorch and Scikit-learn, and successfully run a simple HuggingFace pipeline (which confirms the `transformers` library is working).

--- Environment Check ---
PyTorch Version: X.Y.Z
Scikit-learn Version: X.Y.Z
CUDA Available: [True/False]
HuggingFace Pipeline Test: SUCCESS
--- Installation Successful ---

## 📦 Core Dependencies

The following key libraries are installed (see `requirements.txt` for full list):

- **PyTorch/Torchvision:** For deep learning research.
- **HuggingFace Transformers/Datasets:** Essential for working with modern LLMs and safety models.
- **Numpy/Scikit-learn:** For general data manipulation and classic ML tasks.
- **Jupyter/Tqdm:** For development and progress visualization.

**Action:** Create this file in your `repo_01_environment_check` directory.
