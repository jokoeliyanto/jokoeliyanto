import fitz
from pathlib import Path

pdf_file = Path("data_course/dicoding/sertifikat_course_184_684733_150920132916.pdf")
output_folder = Path("data_course/dicoding")

try:
    doc = fitz.open(pdf_file)
    page = doc[0]
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
    
    output_name = output_folder / f"{pdf_file.stem}.png"
    pix.save(str(output_name))
    doc.close()
    
    print(f"Converted: {output_name}")
except Exception as e:
    print(f"Error: {e}")
