import fitz

def extract_pdf_text(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text() + "\n"
    return text

if __name__ == "__main__":
    pdf_path = "Pitch Deck - Fatehpuria Hygiene - IRA M26 (2).pdf"
    text = extract_pdf_text(pdf_path)
    with open("extracted_content.txt", "w") as f:
        f.write(text)
    print("Content saved to extracted_content.txt")
