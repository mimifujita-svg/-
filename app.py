import io
import streamlit as st
from PyPDF2 import PdfReader, PdfWriter

st.set_page_config(page_title="PDF便利ツール", page_icon="📄", layout="centered")

st.title("📄 PDF 分割・結合ツール")
st.write("スマホやタブレットからでも、PDFの結合や分割が簡単にできます。")

tab1, tab2 = st.tabs(["🔗 PDFを結合", "✂️ PDFを分割"])

# --- PDF結合 ---
with tab1:
    st.subheader("PDF結合")
    uploaded_files = st.file_uploader(
        "PDFファイルをすべて選択してください",
        type="pdf",
        accept_multiple_files=True,
        key="merge_upload"
    )

    if uploaded_files:
        if st.button("結合を実行", key="merge_btn", use_container_width=True):
            with st.spinner("処理中..."):
                try:
                    writer = PdfWriter()
                    for uploaded_file in uploaded_files:
                        reader = PdfReader(uploaded_file)
                        for page in reader.pages:
                            writer.add_page(page)

                    output_pdf = io.BytesIO()
                    writer.write(output_pdf)
                    output_pdf.seek(0)

                    st.download_button(
                        label="⬇️ 結合したPDFを保存",
                        data=output_pdf,
                        file_name="merged.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"エラー: {e}")

# --- PDF分割 ---
with tab2:
    st.subheader("PDF分割")
    uploaded_file = st.file_uploader(
        "分割したいPDFファイルを選択してください", type="pdf", key="split_upload"
    )

    if uploaded_file:
        if st.button("分割を実行", key="split_btn", use_container_width=True):
            with st.spinner("処理中..."):
                try:
                    reader = PdfReader(uploaded_file)
                    base_name = uploaded_file.name.replace(".pdf", "")

                    for i, page in enumerate(reader.pages):
                        writer = PdfWriter()
                        writer.add_page(page)

                        output_pdf = io.BytesIO()
                        writer.write(output_pdf)
                        output_pdf.seek(0)

                        st.download_button(
                            label=f"⬇️ {base_name}_ページ_{i+1}.pdf を保存",
                            data=output_pdf,
                            file_name=f"{base_name}_{i+1}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"エラー: {e}")