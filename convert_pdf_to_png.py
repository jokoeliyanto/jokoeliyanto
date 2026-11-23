import fitz
from pathlib import Path

pdf_folder = Path("data_course/datacamp_course")
output_folder = Path("data_course/datacamp_course")

# pdf_folder = Path("profesional_certification/datacamp")
# output_folder = Path("profesional_certification/datacamp")

output_folder.mkdir(parents=True, exist_ok=True)

pdf_files = list(pdf_folder.glob("*.pdf"))

for pdf_file in pdf_files:
    print(f"Converting {pdf_file.name}...")
    
    try:
        doc = fitz.open(pdf_file)
        page = doc[0]
        
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        
        output_name = output_folder / f"{pdf_file.stem}.png"
        pix.save(output_name)
        
        doc.close()
        print(f"✓ Saved: {output_name}")
    except Exception as e:
        print(f"✗ Error: {e}")

print(f"\nSelesai! {len(pdf_files)} file dikonversi.")
