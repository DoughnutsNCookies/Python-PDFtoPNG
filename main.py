import fitz
import os
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
SCALE = 2.0


def clean_output():
    files = glob.glob(os.path.join(OUTPUT_DIR, "*"))
    removed = 0
    for f in files:
        if os.path.isfile(f) and not f.endswith(".gitkeep"):
            os.remove(f)
            removed += 1
    if removed:
        print(f"Cleaned {removed} file(s) from output folder.")


def convert_pdfs():
    pdf_files = glob.glob(os.path.join(INPUT_DIR, "*.pdf"))

    if not pdf_files:
        print("No PDF files found in the input folder. Drop a PDF into 'input/' and run again.")
        return

    total_pages = 0
    matrix = fitz.Matrix(SCALE, SCALE)

    for pdf_path in pdf_files:
        pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
        print(f"Processing: {os.path.basename(pdf_path)}")

        try:
            doc = fitz.open(pdf_path)
        except Exception as e:
            print(f"  WARNING: Could not open '{os.path.basename(pdf_path)}' — {e}. Skipping.")
            continue

        try:
            for page_num in range(len(doc)):
                page = doc[page_num]
                pixmap = page.get_pixmap(matrix=matrix)
                out_filename = f"{pdf_name}_page_{page_num + 1:03d}.png"
                out_path = os.path.join(OUTPUT_DIR, out_filename)
                pixmap.save(out_path)
                print(f"  Saved page {page_num + 1}/{len(doc)} -> {out_filename}")
                total_pages += 1
        except Exception as e:
            print(f"  WARNING: Error converting '{os.path.basename(pdf_path)}' — {e}. Skipping.")
        finally:
            doc.close()

    print(f"\nDone. Converted {total_pages} page(s) from {len(pdf_files)} PDF(s).")


if __name__ == "__main__":
    clean_output()
    convert_pdfs()
