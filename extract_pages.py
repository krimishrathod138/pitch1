import fitz
import os

def extract_pages(pdf_path, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    doc = fitz.open(pdf_path)
    for i in range(len(doc)):
        page = doc[i]
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2)) # 2x zoom for better quality
        output_path = os.path.join(output_dir, f"page_{i+1}.png")
        pix.save(output_path)
        print(f"Saved {output_path}")

if __name__ == "__main__":
    pdf_path = "Pitch Deck - Fatehpuria Hygiene - IRA M26 (2).pdf"
    extract_pages(pdf_path, ".")
