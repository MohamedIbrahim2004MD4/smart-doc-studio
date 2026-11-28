from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file) -> str:
    """يستخرج النص الكامل من ملف PDF مرفوع ويرتبه حسب رقم الصفحة."""
    reader = PdfReader(uploaded_file)
    pages_text = []

    for index, page in enumerate(reader.pages, start=1):
        page_content = (page.extract_text() or "").strip()
        if page_content:
            pages_text.append(f"--- صفحة {index} ---\n{page_content}")

    return "\n\n".join(pages_text).strip()