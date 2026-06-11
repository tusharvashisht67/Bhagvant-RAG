import fitz
import pytesseract
from PIL import Image
import os

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

pdf = fitz.open("bhagavad_gita.pdf")

all_text = []

for page_num in range(len(pdf)):
    print(f"Processing page {page_num + 1}/{len(pdf)}")

    page = pdf[page_num]

    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
    img_file = f"temp_{page_num}.png"
    pix.save(img_file)

    text = pytesseract.image_to_string(Image.open(img_file))
    all_text.append(text)

    os.remove(img_file)

with open("bhagavad_gita_text.txt", "w", encoding="utf-8") as f:
    f.write("\n\n".join(all_text))

print("Done! Text saved to bhagavad_gita_text.txt")

print("Total pages:", len(pdf))
print("Total characters extracted:", len("".join(all_text)))