import fitz
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

print("Opening PDF...")
pdf = fitz.open("bhagavad_gita.pdf")

print("Converting page...")
page = pdf[0]

pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
pix.save("page1.png")

print("Running OCR...")

try:
    text = pytesseract.image_to_string(Image.open("page1.png"))
    print("OCR completed")
    print(text[:1000])
except Exception as e:
    print("ERROR:")
    print(e)