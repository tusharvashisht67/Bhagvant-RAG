from pypdf import PdfReader

reader = PdfReader("bhagavad_gita.pdf")  # apni PDF ka naam

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text

print("Total Characters:", len(text))

print("\nFirst 1000 Characters:\n")
print(text[:1000])