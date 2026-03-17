import fitz
import json

def analyze_pdf(path):
    doc = fitz.open(path)
    analysis = []
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Get background color - usually the first rect that covers the page
        # Or we can just get the color of the pixel at (0,0) after rendering
        pix = page.get_pixmap()
        bg_color_rgb = pix.pixel(0, 0)
        bg_color_hex = '#%02x%02x%02x' % bg_color_rgb
        
        text_blocks = []
        blocks = page.get_text("dict")["blocks"]
        for b in blocks:
            if "lines" in b:
                for l in b["lines"]:
                    for s in l["spans"]:
                        text_blocks.append({
                            "text": s["text"],
                            "size": s["size"],
                            "font": s["font"],
                            "color": '#%06x' % s["color"],
                            "bbox": s["bbox"]
                        })
        
        analysis.append({
            "page": page_num + 1,
            "bg_color": bg_color_hex,
            "text": text_blocks
        })
    
    return analysis

if __name__ == "__main__":
    pdf_path = "Pitch Deck - Fatehpuria Hygiene - IRA M26 (2).pdf"
    data = analyze_pdf(pdf_path)
    with open("pdf_analysis.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Analysis complete. Saved to pdf_analysis.json")
