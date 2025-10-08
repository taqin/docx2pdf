#!/usr/bin/env python3
"""
DOCX to PDF Converter

This script converts all DOCX files in the 'input' folder to PDF format
and saves them in the 'output' folder using the docx2pdf library.

Requirements:
- docx2pdf library (pip install docx2pdf)
- Microsoft Word installed on the system (required by docx2pdf)

Usage:
    python convert_docx_to_pdf.py
"""

import os
import sys
from pathlib import Path
from docx2pdf import convert


# Directory constants
INPUT_DIR = "input"
OUTPUT_DIR = "output"


def setup_directories():
    """Create input and output directories if they don't exist."""
    Path(INPUT_DIR).mkdir(exist_ok=True)
    Path(OUTPUT_DIR).mkdir(exist_ok=True)
    print(f"✓ Directories '{INPUT_DIR}' and '{OUTPUT_DIR}' are ready")


def get_docx_files():
    """Get all DOCX files from the input directory."""
    input_path = Path(INPUT_DIR)
    docx_files = list(input_path.glob("*.docx"))
    
    # Filter out temporary Word files (starting with ~$)
    docx_files = [f for f in docx_files if not f.name.startswith("~$")]
    
    return docx_files


def convert_file(input_file_path, output_file_path):
    """Convert a single DOCX file to PDF."""
    try:
        convert(str(input_file_path), str(output_file_path))
        return True
    except Exception as e:
        print(f"✗ Error converting {input_file_path.name}: {e}")
        return False


def main():
    """Main function to orchestrate the conversion process."""
    print("DOCX to PDF Converter")
    print("=" * 30)
    
    # Setup directories
    setup_directories()
    
    # Get all DOCX files
    docx_files = get_docx_files()
    
    if not docx_files:
        print(f"No DOCX files found in '{INPUT_DIR}' folder.")
        print(f"Please add some .docx files to the '{INPUT_DIR}' folder and run again.")
        return
    
    print(f"Found {len(docx_files)} DOCX file(s) to convert:")
    for file in docx_files:
        print(f"  - {file.name}")
    
    print("\nStarting conversion...")
    
    # Convert each file
    successful_conversions = 0
    for docx_file in docx_files:
        output_file = Path(OUTPUT_DIR) / f"{docx_file.stem}.pdf"
        
        print(f"Converting {docx_file.name}...", end=" ")
        
        if convert_file(docx_file, output_file):
            print("✓ Success")
            successful_conversions += 1
        else:
            print("✗ Failed")
    
    # Summary
    print("\n" + "=" * 30)
    print(f"Conversion complete!")
    print(f"Successfully converted: {successful_conversions}/{len(docx_files)} files")
    
    if successful_conversions > 0:
        print(f"PDF files saved in '{OUTPUT_DIR}' folder")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nConversion interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)
