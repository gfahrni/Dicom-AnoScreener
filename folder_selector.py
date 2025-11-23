import sys
import argparse
import tkinter as tk
from tkinter import filedialog
import os


def select_folder(title: str = "Select DICOM folder"):
    """Open a Tkinter folder chooser on top and default to Desktop."""
    root = tk.Tk()
    root.withdraw()  # hide the main window
    root.attributes('-topmost', True)  # always on top
    
    # Set the default folder to Desktop
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    
    folder_path = filedialog.askdirectory(title=title, initialdir=desktop)
    return folder_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quick test for select_folder()")
    parser.add_argument("-t", "--title", default="Select DICOM folder", help="Title for the folder dialog")
    args = parser.parse_args()

    selected = select_folder(title=args.title)
    if not selected:
        print("No folder selected.")
        sys.exit(1)
    print(selected)
