from pypdf import PdfReader

reader = PdfReader("bhagavad_gita.pdf")

print("Pages:", len(reader.pages))

page = reader.pages[0]

print(page.extract_text())