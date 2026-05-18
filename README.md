# 📄 DocuLens: Advanced OCR & Entity Parser

**DocuLens** is a high-performance document intelligence pipeline that transforms unstructured PDFs into structured, actionable JSON data. Combining state-of-the-art OCR with intelligent pattern recognition, it doesn't just "read" text—it understands the context.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PaddleOCR](https://img.shields.io/badge/PaddleOCR-Red?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)

---

## 🚀 Key Features

- **🎯 Layout-Aware OCR**: Powered by **PaddleOCR**, maintaining the structural integrity of tables and multi-column documents.
- **🧠 Intelligent Entity Extraction**: Custom-built regex and keyword-based parser for identifying:
  - Names, Emails, and Phone Numbers
  - Skills (Python, AI, ML, etc.)
  - Education and Experience history
  - Organizations and Locations
- **🛠️ Advanced Image Preprocessing**: Robust **OpenCV** pipeline featuring:
  - **Deskewing**: Automatically corrects rotated scans.
  - **Adaptive Thresholding**: Ensures clarity even in uneven lighting.
  - **Noise Removal**: Eliminates graininess for higher OCR accuracy.
- **🖥️ Interactive Dashboard**: A sleek **Streamlit** UI for real-time PDF processing and JSON visualization.
- **📦 Batch Processing**: Command-line support for processing entire directories of documents.

---

## 🛠️ Tech Stack

- **Core Logic**: Python 3.x
- **OCR Engine**: [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- **Image Processing**: OpenCV, NumPy
- **PDF Handling**: pdf2image (Poppler)
- **Frontend**: Streamlit
- **Parsing**: Regular Expressions (RE)

---

## 🏁 Getting Started

### Prerequisites

1. **Python 3.8+**
2. **Poppler**: Required for PDF to Image conversion.
   - *Windows*: Download from [GitHub](https://github.com/oschwartz10612/poppler-windows/releases) and add to PATH.
   - *Linux*: `sudo apt-get install poppler-utils`

### Installation

```bash
# Clone the repository
git clone https://github.com/thanush0/DocuLens.git
cd DocuLens

# Install dependencies
pip install -r requirements.txt
```

---

## 📖 Usage

### 1. Launch the Web Dashboard
Experience the full power of DocuLens through an interactive UI:
```bash
streamlit run app.py
```

### 2. CLI / Batch Processing
To process a single file or a folder via script:
```python
from main import process_pdf, batch_process

# Single File
process_pdf("my_document.pdf")

# Entire Folder
batch_process("input_folder/")
```

---

## 📂 Project Structure

```text
D:\OCR\
├── app.py             # Streamlit Web Interface
├── main.py            # Entry point for processing logic
├── ocr_engine.py      # PaddleOCR integration & layout logic
├── parser.py          # Entity extraction & text cleaning
├── preprocess.py      # OpenCV image enhancement pipeline
├── requirements.txt   # Project dependencies
└── output/            # Generated JSON results
```

---

## 📊 Sample Output (JSON)

```json
{
    "name": "John Doe",
    "emails": ["john.doe@gmail.com"],
    "skills": ["Python", "TensorFlow", "React"],
    "location": ["Chennai, Tamil Nadu"],
    "education": ["B.Tech in Computer Science"]
}
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.
