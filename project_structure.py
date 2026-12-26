
import os

# Main project directory
PROJECT_NAME = "Road_Repair_Priority_map"

# Folder structure
folders = [
    "dataset/raw/RDD2022",
    "dataset/processed/images/train",
    "dataset/processed/images/val",
    "dataset/processed/labels/train",
    "dataset/processed/labels/val",

    "models/pretrained",
    "models/trained",

    "src/data_preparation",
    "src/detection",
    "src/tracking",
    "src/gps",
    "src/mapping",
    "src/utils",

    "videos",
    "gps_data",

    "outputs/detections",
    "outputs/tracked",
    "outputs/reports",

    "maps",
    "experiments/training_results",

    "app",
    "tests"
]

# Python files to create
files = [
    "src/__init__.py",
    "src/data_preparation/__init__.py",
    "src/data_preparation/explore_dataset.py",
    "src/data_preparation/convert_annotations.py",
    "src/data_preparation/split_dataset.py",

    "src/detection/__init__.py",
    "src/detection/train.py",
    "src/detection/evaluate.py",
    "src/detection/detect.py",

    "src/tracking/__init__.py",
    "src/tracking/track_damage.py",

    "src/gps/__init__.py",
    "src/gps/gps_processing.py",
    "src/gps/gps_matching.py",

    "src/mapping/__init__.py",
    "src/mapping/road_segmentation.py",
    "src/mapping/priority_scoring.py",
    "src/mapping/generate_map.py",

    "src/utils/__init__.py",
    "src/utils/config.py",

    "app/dashboard.py",
    "tests/test_priority_scoring.py",

    "main.py",
    "requirements.txt",
    "README.md",
    ".gitignore"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files without overwriting existing content
for file in files:
    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8") as f:
            pass

print("\nROAD REPAIR PRIORITY MAP")
print("------------------------")
print("Project folders created successfully!")
print("Project files created successfully!")
print("Total folders:", len(folders))
print("Total files:", len(files))

