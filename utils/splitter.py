import sys
import os
from PyPDF2 import PdfReader, PdfWriter

def create_unique_folder(base_folder):
    folder = base_folder
    counter = 1
    while os.path.exists(folder):
        folder = f"{base_folder}_{counter}"
        counter += 1
    if folder != base_folder:
        print(f"Warning: Folder '{base_folder}' already exists. Using '{folder}' instead.")
    os.makedirs(folder)
    return folder

def split_pdf(input_path, output_folder):
    reader = PdfReader(input_path)
    output_folder = create_unique_folder(output_folder)
    os.makedirs(output_folder, exist_ok=True)

    for i, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        output_file = os.path.join(output_folder, f'page_{i}.pdf')
        with open(output_file, "wb") as f:
            writer.write(f)
    print(f'Split "{input_path}" into {len(reader.pages)} pages in "{output_folder}".')

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print('Usage: python splitter.py input.pdf output_folder')
    else:
        split_pdf(sys.argv[1], sys.argv[2])