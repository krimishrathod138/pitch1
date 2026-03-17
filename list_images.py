import fitz

def list_images_per_page(path):
    doc = fitz.open(path)
    for page_num in range(len(doc)):
        page = doc[page_num]
        image_list = page.get_images(full=True)
        print(f"Page {page_num+1}: {len(image_list)} images")
        for img_index, img in enumerate(image_list):
            xref = img[0]
            print(f"  - Image {img_index} (xref: {xref})")

if __name__ == "__main__":
    list_images_per_page("Pitch Deck - Fatehpuria Hygiene - IRA M26 (2).pdf")
