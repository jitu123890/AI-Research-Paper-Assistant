import fitz


def load_pdf(pdf_path):
    text = ""

    doc = fitz.open("data/Cancer.pdf")

    for page in doc:
        text += page.get_text()

    doc.close()

    return text