# AVIF Image Converter (Web UI)

## Setup Instructions

1. Open in PyCharm (or any IDE).

2. Create a virtual environment:
   ----cmd
   python -m venv venv
   venv\Scripts\activate    # for Windows
   

3. Install libraries for python (all are in requirement text file):
   
   pip install -r requirements.txt
   

4. Run the Streamlit:
   cmd---
   streamlit run avif_converter.py
   

5. Open browser at(http://localhost:8501)



Features initial: 
- Upload multiple images (JPG, PNG, GIF, WebP, TIFF, BMP, HEIC/HEIF).
- Convert them all to **AVIF**.
- Adjustable quality.
- Download individually or all as a ZIP.
