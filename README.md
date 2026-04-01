**#File Converter**

A Python desktop application for converting common file types using a simple graphical interface.

## Features

- Convert PDF to JPG / PNG
- Convert JPG / PNG / BMP / WEBP to PDF
- Convert TXT to PDF
- Convert DOCX to TXT
- File explorer support for selecting files
- Output location selection
- Standalone Windows executable support

## Technologies Used

- Python
- Tkinter
- Pillow
- PyMuPDF
- python-docx
- reportlab

## Installation

Install required packages:

pip install pillow pymupdf python-docx reportlab

## Run the Application

python file_converter.py

## Build Standalone EXE

Install PyInstaller:

python -m pip install pyinstaller

Build executable:

python -m PyInstaller --onefile --windowed file_converter.py

The executable will be created inside:

dist/

## Supported File Types

| Input | Output |
|------|------|
| PDF | JPG, PNG |
| JPG / PNG / BMP / WEBP | PDF, Image formats |
| TXT | PDF |
| DOCX | TXT |

## Project Purpose

This project was created to provide a simple local file conversion utility without requiring online tools.

## Author

Sudhakar
