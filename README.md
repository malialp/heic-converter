# HEIC to PNG Converter

A simple Python script that converts HEIC image files to PNG format while preserving all metadata (EXIF, ICC profile, XMP).

## Features

- Converts HEIC files to PNG format
- Preserves EXIF data, ICC color profiles, and XMP metadata
- Automatically corrects image orientation based on EXIF data
- Batch processing of multiple files
- Simple command-line interface

## Requirements

- Python 3.7+
- Pillow (PIL)
- pillow-heif

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd heic_converter
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Linux/Mac
```

3. Install required packages:
```bash
pip install pillow pillow-heif
```

## Usage

1. Place your HEIC files in the `input` folder
2. Run the script:
```bash
python main.py
```

3. Converted PNG files will be saved in the `output` folder

## Project Structure

```
heic_converter/
├── input/          # Place your HEIC files here
├── output/         # Converted PNG files will be saved here
├── main.py         # Main conversion script
└── README.md       # This file
```

## How it Works

The script uses the `pillow-heif` library to open HEIC files and converts them to PNG format using Pillow. It preserves:

- **EXIF data**: Camera settings, GPS coordinates, timestamps
- **ICC profiles**: Color space information
- **XMP metadata**: Additional metadata from Adobe applications
- **Image orientation**: Automatically rotates images based on EXIF orientation data

## License

This project is open source and available under the MIT License.
