# # from pypdf import PdfReader
import pymupdf
import extractor
path = "assects/resume.pdf"
# print(path)
# # pdf = PdfReader(path)

pdf = pymupdf.open(path)

t = ""

for page in pdf:
    text = page.get_text()
    if text:
        t += text + "\n"

extractor.get_data(text)



