import io
import zipfile
from pathlib import Path

import streamlit as st
from PIL import Image
import pillow_avif

# Streamlit UI look
st.set_page_config(page_title="AVIF Image Converter", page_icon="🖼️", layout="wide")
st.title("🖼️ Convert Images to AVIF (Bulk Supported)")
st.sidebar.header("Settings")
quality = st.sidebar.slider("AVIF Quality", 30, 100, 80)
max_side = st.sidebar.number_input("Max side (px, keep aspect ratio)", min_value=0, value=0, step=100)

uploaded_files = st.file_uploader(
    "Upload images",
    type=["jpg", "jpeg", "png", "webp", "gif", "tiff", "bmp", "heic", "heif"],
    accept_multiple_files=True
)


def convert_to_avif(file, quality, max_side):
    img = Image.open(file)

    # Resize if needed
    if max_side and max_side > 0:
        w, h = img.size
        scale = min(max_side / w, max_side / h)
        if scale < 1.0:
            img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)

    # Ensure RGB for AVIF
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGB")

    buffer = io.BytesIO()
    img.save(buffer, format="AVIF", quality=quality)
    buffer.seek(0)
    return buffer


if uploaded_files:
    avif_files = []
    st.subheader("Preview & Individual Downloads")
    for file in uploaded_files:
        st.image(file, use_container_width=True, caption=file.name)

        out_buf = convert_to_avif(file, quality, max_side)
        out_name = Path(file.name).stem + ".avif"

        # Save in memory for ZIP
        avif_files.append((out_name, out_buf.getvalue()))

        # Individual download
        st.download_button(
            label=f"⬇️ Download {out_name}",
            data=out_buf,
            file_name=out_name,
            mime="image/avif",
        )

    # Bulk ZIP download
    if avif_files:
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w") as zipf:
            for name, data in avif_files:
                zipf.writestr(name, data)
        zip_buffer.seek(0)

        st.success(f"Converted {len(avif_files)} images to AVIF 🎉")
        st.download_button(
            label="⬇️ Download All as ZIP",
            data=zip_buffer,
            file_name="converted_avif_images.zip",
            mime="application/zip",
        )
