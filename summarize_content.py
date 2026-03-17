import json

def generate_content_summary(analysis_path):
    with open(analysis_path, 'r') as f:
        data = json.load(f)
    
    summary = ""
    for page in data:
        summary += f"\n--- PAGE {page['page']} (BG: {page['bg_color']}) ---\n"
        # Sort text blocks by y coordinate, then x
        text_blocks = sorted(page['text'], key=lambda x: (x['bbox'][1], x['bbox'][0]))
        
        current_line_y = -1
        line_text = ""
        for block in text_blocks:
            if abs(block['bbox'][1] - current_line_y) > 5:
                if line_text:
                    summary += line_text + "\n"
                line_text = block['text']
                current_line_y = block['bbox'][1]
            else:
                line_text += " " + block['text']
        if line_text:
            summary += line_text + "\n"
            
    return summary

if __name__ == "__main__":
    summary = generate_content_summary("pdf_analysis.json")
    with open("full_content_summary.txt", "w") as f:
        f.write(summary)
    print("Full content summary saved to full_content_summary.txt")
