
from pathlib import Path

from analytics.data_loader import load_transactions
from analytics.transaction_analyzer import get_transaction_summary
from ingestion.pdf_processor import extract_pdf, create_chunks


print("\n========== BANKING DATA VERIFICATION ==========")

# 1. Check dataset
print("\n1. Checking banking dataset...")

df = load_transactions()

print("Dataset loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

summary = get_transaction_summary(df)

print("\nTransaction Summary:")

for key, value in summary.items():
    print(f"{key}: {value}")


# 2. Check PDF
print("\n2. Checking banking policy PDF...")

pdf_path = Path("data/documents/banking_policy.pdf")

if not pdf_path.exists():
    raise FileNotFoundError(f"PDF not found: {pdf_path}")

pages = extract_pdf(str(pdf_path))

chunks = create_chunks(pages)

print("PDF loaded successfully!")
print("Pages extracted:", len(pages))
print("Chunks generated:", len(chunks))

if pages:
    print("\nFirst page preview:")
    print(pages[0]["text"][:500])


print("\n========== VERIFICATION COMPLETED ==========")