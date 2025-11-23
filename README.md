# Dicom AnoScreener

**Dicom AnoScreener** is a Python utility for scanning DICOM folders and extracting sensitive metadata.
It generates a consolidated text report summarizing sensitive information present in DICOM files within a given folder.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [License](#license)

---

## Features

- Recursively explore DICOM folders from a root directory.
- Extract sensitive metadata defined in `sensitive_tags.py`.
- Generate a consolidated text report in an output folder.
- Optional graphical folder selection using Tkinter.

---

## Installation

1. Clone the repository:

```bash
git clone <YOUR_REPO_URL>
cd Projet-Dicom-AnoScreener
```

2. Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # macOS / Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install pydicom
```

> Tkinter is typically included with Python. Make sure it is available in your installation.

---

## Usage

### Run the main script

```bash
python main.py
```

- By default, the root folder and output folder are configured in `main.py`.
- You can enable the graphical folder selector by modifying the flags:

```python
USE_FOLDER_SELECTOR = True
USE_OUTPUT_FOLDER_SELECTOR = True
```

### Example Output

A report will be generated in the output folder, e.g.:  

```
dicom_metadata_report_radtrainer_data.txt
```

Example content:

```
Folder: /Users/username/Desktop/radtrainer_data/Patient01
  PatientName: John Doe
  PatientID: 12345
  StudyDate: 2025-11-23
...
```

---

## Configuration

- **Root folder**: `ROOT_FOLDER` in `main.py`
- **Output folder**: `OUTPUT_FOLDER` in `main.py`
- **Sensitive tags**: configurable in `sensitive_tags.py`

> You can customize the `SENSITIVE_TAGS` list to add or remove metadata fields to extract.

---

## Project Structure

```
Projet-Dicom-AnoScreener/
│
├── LICENSE
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── folder_selector.py
├── sensitive_tags.py
```

---

## License

This project is licensed under the MIT License.

```
MIT License
```

---

## Disclaimer

This project handles DICOM files that may contain sensitive patient data.
Ensure compliance with patient privacy regulations (e.g., HIPAA, GDPR).

