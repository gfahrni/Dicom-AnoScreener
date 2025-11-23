import os
import pydicom
from sensitive_tags import SENSITIVE_TAGS  # Import the list of sensitive DICOM tags

# -----------------------
# USER CONFIGURATION
# -----------------------

# Root folder to scan
ROOT_FOLDER = "/Users/XXXX/Desktop/DATA" # <-- Change this to your DICOM root folder path

# Output folder for the report
OUTPUT_FOLDER = "/Users/XXXX/Desktop/radtrainer_reports" # <-- Change this to your desired output folder path

# Options to use a graphical folder selector
USE_FOLDER_SELECTOR = False           # To select ROOT_FOLDER
USE_OUTPUT_FOLDER_SELECTOR = False    # To select OUTPUT_FOLDER

if USE_FOLDER_SELECTOR:
    from folder_selector import select_folder
    ROOT_FOLDER = select_folder()

if USE_OUTPUT_FOLDER_SELECTOR:
    from folder_selector import select_folder
    OUTPUT_FOLDER = select_folder()

# Create the output folder if it doesn't exist
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)
    print(f"Output folder created: {OUTPUT_FOLDER}")

# -----------------------
# Function to scan folders
# -----------------------
def find_dicom_folders(root_folder):
    dicom_folders = []
    print(f"Scanning folders starting from: {root_folder}")
    for dirpath, dirnames, filenames in os.walk(root_folder):
        if any(f.lower().endswith('.dcm') for f in filenames):
            print(f"→ DICOM folder found: {dirpath}")
            dicom_folders.append(dirpath)
    print(f"Total DICOM folders found: {len(dicom_folders)}")
    return dicom_folders

# -----------------------
# Function to extract sensitive metadata
# -----------------------
def extract_sensitive_metadata(dicom_folder):
    print(f"Extracting metadata from folder: {dicom_folder}")
    metadata_dict = {}
    for f in os.listdir(dicom_folder):
        if f.lower().endswith('.dcm'):
            path = os.path.join(dicom_folder, f)
            print(f"  Reading file: {f}")
            try:
                ds = pydicom.dcmread(path, stop_before_pixels=True)
                for tag in SENSITIVE_TAGS:
                    value = getattr(ds, tag, None)
                    if value is not None:
                        if tag not in metadata_dict:
                            metadata_dict[tag] = value
                        elif value != metadata_dict[tag]:
                            if not isinstance(metadata_dict[tag], list):
                                metadata_dict[tag] = [metadata_dict[tag]]
                            if value not in metadata_dict[tag]:
                                metadata_dict[tag].append(value)
            except Exception as e:
                print(f"  Error reading {f}: {e}")
    print(f"→ Metadata extracted for {dicom_folder}")
    return metadata_dict

# -----------------------
# Utility function
# -----------------------
def get_folder_name(folder_path):
    return os.path.basename(folder_path)

# -----------------------
# Main script
# -----------------------
def main():
    root_folder = ROOT_FOLDER

    # Output filename
    folder_name = get_folder_name(root_folder)
    output_file = os.path.join(OUTPUT_FOLDER, f"dicom_metadata_report_{folder_name}.txt")

    dicom_folders = find_dicom_folders(root_folder)

    all_metadata = {}

    for folder in dicom_folders:
        metadata = extract_sensitive_metadata(folder)
        all_metadata[folder] = metadata

    # Save report in OUTPUT_FOLDER
    with open(output_file, 'w', encoding='utf-8') as f:
        for folder, meta in all_metadata.items():
            f.write(f"Folder: {folder}\n")
            if meta:
                for tag, value in meta.items():
                    f.write(f"  {tag}: {value}\n")
            else:
                f.write("  No sensitive fields found.\n")
            f.write("\n")

    print(f"Report generated: {output_file}")

if __name__ == "__main__":
    main()
