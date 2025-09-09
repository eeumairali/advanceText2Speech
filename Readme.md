# Kokoro-ONNX Setup Instructions

## 1. Install uv (Python package manager)

- Visit the official uv documentation: https://docs.astral.sh/uv/getting-started/installation
- For Windows (PowerShell):
  ```powershell
  pip install uv
  ```
- For macOS/Linux:
  ```bash
  pip install uv
  ```

## 2. Create and activate a virtual environment

- In your project folder, run:
  ```powershell
  uv venv --seed -p 3.12
  .venv\Scripts\Activate.ps1
  ```
  (For macOS/Linux, use `source .venv/bin/activate`)

## 2.5 also install g2p_en using uv pip install g2p_en
## 3. Install dependencies

- Run:
  ```powershell
  uv pip install -U kokoro-onnx soundfile
  ```
  (If you need phoneme conversion for other languages, see the README for additional packages.)

## 4. Download model files

- Download these files and place them in your working directory:
  - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

## 5. Run your script

- Example:
  ```powershell
  uv run english.py
  ```

---
For troubleshooting and more details, see the official documentation and README in the repository.
