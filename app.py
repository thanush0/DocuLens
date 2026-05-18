import streamlit as st
from main import process_pdf
import tempfile
import os
import time

st.set_page_config(
    page_title="Advanced OCR Scanner",
    layout="wide"
)

st.title("📄 Advanced OCR Scanner")
st.markdown("Upload a PDF and extract structured data using OCR + AI")

# Sidebar settings
st.sidebar.header("⚙️ Settings")

dpi = st.sidebar.slider("DPI (Quality vs Speed)", 200, 500, 300)
show_full_text = st.sidebar.checkbox("Show Full Text", value=True)

# File upload
uploaded_file = st.file_uploader("📤 Upload PDF", type=["pdf"])

if uploaded_file:
    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    st.success(f"Uploaded: {uploaded_file.name}")

    # Process button
    if st.button("🚀 Start OCR Processing"):
        progress_bar = st.progress(0)
        status = st.empty()

        start_time = time.time()

        status.info("🔄 Processing PDF...")

        # Run OCR
        result = process_pdf(
            temp_path,
            dpi=dpi,
            poppler_path=r"C:\poppler\Library\bin"  # remove if already set in PATH
        )

        progress_bar.progress(100)

        end_time = time.time()

        status.success(f"✅ Completed in {round(end_time - start_time, 2)} sec")

        # Layout
        col1, col2 = st.columns(2)

        # LEFT: TEXT
        with col1:
            st.subheader("📄 Extracted Text")

            if show_full_text:
                st.text_area(
                    "OCR Output",
                    result["text"],
                    height=400
                )
            else:
                st.text(result["text"][:1000] + "...")

        # RIGHT: STRUCTURED DATA
        with col2:
            st.subheader("📊 Structured Data")
            st.json(result["structured_data"])

        # Page preview
        st.subheader("📑 Page-wise Preview")

        for page in result.get("pages_preview", []):
            with st.expander(f"Page {page['page']}"):
                st.text(page["text"])

        # Download JSON
        st.subheader("⬇️ Download Results")

        json_str = str(result).replace("'", '"')

        st.download_button(
            label="📥 Download JSON",
            data=json_str,
            file_name="ocr_output.json",
            mime="application/json"
        )

        # Cleanup temp file
        os.remove(temp_path)

else:
    st.info("👆 Upload a PDF file to begin")