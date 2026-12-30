from utils.pdf_loader import load_pdf

text = load_pdf("data/Cancer.pdf")

print("Total Characters:", len(text))
print("\nFirst 1000 Characters:\n")
print(text[:100000])