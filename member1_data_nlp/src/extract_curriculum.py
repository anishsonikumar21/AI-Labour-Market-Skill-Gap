
from pathlib import Path
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_FILE = BASE_DIR / "data" / "curriculum" / "DGT_COPA_Curriculum_2023.pdf"
OUTPUT_FILE = BASE_DIR / "data" / "curriculum" / "DGT_COPA_extracted.txt"


def extract_curriculum():

    print("\n===== DGT COPA CURRICULUM EXTRACTION =====")

    if not PDF_FILE.exists():
        print("ERROR: Curriculum PDF not found!")
        return

    reader = PdfReader(str(PDF_FILE))

    all_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        all_text.append(
            f"\n\n===== PAGE {page_number} =====\n\n{text}"
        )

    extracted_text = "\n".join(all_text)

    OUTPUT_FILE.write_text(
        extracted_text,
        encoding="utf-8"
    )

    print("PDF pages:", len(reader.pages))
    print("Extracted characters:", len(extracted_text))
    print("Output:", OUTPUT_FILE)

    print("\n===== FIRST 5000 CHARACTERS =====")
    print(extracted_text[:5000])


if __name__ == "__main__":
    extract_curriculum()
