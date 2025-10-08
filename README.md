# DOCX to PDF Converter

A simple Python script that converts all DOCX files in an 'input' folder to PDF format and saves them in an 'output' folder.

## Requirements

- Python 3.6+
- Microsoft Word (required by docx2pdf library)
- docx2pdf library

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place your DOCX files in the `input` folder
2. Run the conversion script:
   ```bash
   python convert_docx_to_pdf.py
   ```
3. Find your converted PDF files in the `output` folder

## Features

- Automatically creates input and output directories if they don't exist
- Converts all DOCX files in the input folder
- Skips temporary Word files (those starting with ~$)
- Provides progress feedback and error handling
- Shows conversion summary at the end

## Notes

- The docx2pdf library requires Microsoft Word to be installed on your system
- Ensure Word is properly licensed and activated
- Large files may take some time to convert

## Troubleshooting

If you encounter issues:
1. Ensure Microsoft Word is installed and properly licensed
2. Check that your DOCX files are not corrupted
3. Make sure the input folder contains valid DOCX files
4. Verify that you have write permissions to the output folder
