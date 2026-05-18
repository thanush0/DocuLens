from pdf2image import convert_from_path
from preprocess import preprocess_image
from ocr_engine import extract_text, extract_text_with_layout
from parser import extract_structured_data

import json
import os
import time


def process_pdf(pdf_path, output_folder="output", dpi=300, poppler_path=None):
    print(f"\n📄 Processing: {pdf_path}")

    if not os.path.exists(pdf_path):
        print("❌ File not found!")
        return None

    start_time = time.time()

    try:
        images = convert_from_path(
            pdf_path,
            dpi=dpi,
            poppler_path=r"C:\\Users\\thanu\\Desktop\\0\\poppler-25.12.0\\Library\\bin"  # optional
        )
    except Exception as e:
        print(f"❌ PDF conversion failed: {e}")
        return None

    full_text = ""
    pages_data = []

    for i, img in enumerate(images):
        print(f"➡️ Processing page {i+1}/{len(images)}")

        try:
            processed_img = preprocess_image(img)

            # Use layout-aware extraction (better)
            page_text = extract_text_with_layout(processed_img)

            full_text += page_text + "\n"

            pages_data.append({
                "page": i + 1,
                "text": page_text[:1000]  # preview only
            })

        except Exception as e:
            print(f"⚠️ Error on page {i+1}: {e}")
            continue

    # Structured extraction
    structured = extract_structured_data(full_text)

    # Output folder
    os.makedirs(output_folder, exist_ok=True)

    base_name = os.path.basename(pdf_path).replace(".pdf", "")

    output_json = {
        "file": pdf_path,
        "total_pages": len(images),
        "processing_time_sec": round(time.time() - start_time, 2),
        "text": full_text,
        "pages_preview": pages_data,
        "structured_data": structured
    }

    output_file = os.path.join(output_folder, base_name + ".json")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output_json, f, indent=4, ensure_ascii=False)

    print(f"✅ Saved: {output_file}")
    print(f"⏱️ Time taken: {output_json['processing_time_sec']} sec")

    return output_json


def batch_process(folder, output_folder="output"):
    if not os.path.exists(folder):
        print("❌ Folder not found!")
        return

    files = [f for f in os.listdir(folder) if f.endswith(".pdf")]

    if not files:
        print("⚠️ No PDF files found")
        return

    print(f"\n📂 Batch processing {len(files)} files...\n")

    for file in files:
        process_pdf(os.path.join(folder, file), output_folder)


if __name__ == "__main__":
    # 🔹 Single file
    process_pdf(
        "YAZHINI_R_RESUME.pdf",
        poppler_path=r"C:\poppler\Library\bin"  # remove if already in PATH
    )

    # 🔹 Batch mode
    # batch_process("pdfs/")