import sys
import os
from PyPDF2 import PdfMerger

def create_unique_file(output_file):
    base, ext = os.path.splitext(output_file)
    counter = 1
    new_file = output_file
    
    while os.path.exists(new_file):
        new_file = f'{base}_{counter}{ext}'
        counter += 1
    
    if new_file != output_file:
        print(f"Warning: File '{output_file}' already exists. Using '{new_file}' instead.")
    
    return new_file

def gather_pdfs(inputs):
    pdf_files = []
    for path in inputs:
        if os.path.isfile(path) and path.lower().endswith(".pdf"):
            pdf_files.append(path)
        elif os.path.isdir(path):
            for file in sorted(os.listdir(path)):
                if file.lower().endswith(".pdf"):
                    pdf_files.append(os.path.join(path, file))
        else:
            print(f"Warning: '{path}' is not a PDF file or folder, skipping.")
    return pdf_files


def merge_pdfs(output_path, input_files):
    merger = PdfMerger()
    for pdf in input_files:
        merger.append(pdf)
    merger.write(output_path)
    merger.close()
    print(f'Merged {len(input_files)} PDFs into "{output_path}".')

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print('Usage: python merger.py "output.pdf" "input1.pdf"||"folder1" "input2.pdf"||"folder2" ...')
    else:
        output_file = sys.argv[1]
        input_paths = sys.argv[2:]
        pdfs_to_merge = gather_pdfs(input_paths)
        if not pdfs_to_merge:
            print('No PDF files found to merge.')
        else:
            merge_pdfs(create_unique_file(output_file), pdfs_to_merge)