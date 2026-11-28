from pathlib import Path
import streamlit as st

from services.gemini_service import MODEL_NAME, summarize_text, translate_text
from services.pdf_service import extract_text_from_pdf

BASE_DIR = Path(__file__).resolve().parent
CSS_PATH = BASE_DIR / "assets" / "styles.css"

st.set_page_config(
    page_title="Smart Doc Studio",
    page_icon="📄",
    layout="wide",
)


def load_css(css_file: Path) -> None:
    if css_file.exists():
        st.markdown(f"<style>{css_file.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


load_css(CSS_PATH)

if "doc_text" not in st.session_state:
    st.session_state.doc_text = ""

with st.sidebar:
    st.markdown("### ⚙️ إعدادات الاستوديو")
    api_key = st.text_input(
        "مفتاح Gemini API",
        type="password",
        placeholder="الصق مفتاح API هنا...",
    )
    st.caption(f"النموذج النشط: `{MODEL_NAME}`")
    st.divider()
    st.markdown(
        "💡 **نصيحة:** ارفع ملف PDF أو اكتب نصاً مباشرة في تبويب **المستند والملخص**، ثم انتقل لتبويب **الترجمة**."
    )

st.markdown(
    """
    <div class="doc-card">
        <h1 style="margin: 0 0 0.35rem 0;">📄 Smart Doc Studio</h1>
        <p style="margin: 0; opacity: 0.85;">
            منصة ذكية لتلخيص مستندات PDF وترجمة النصوص بدعم كامل للغة العربية (RTL) وتصميم متجاوب.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_summary, tab_translate = st.tabs(["📝 المستند والملخص", "🌐 الترجمة الذكية"])

with tab_summary:
    col_input, col_output = st.columns([1.1, 0.9], gap="large")

    with col_input:
        st.markdown('<div class="doc-card">', unsafe_allow_html=True)
        st.subheader("إدخال المستند أو النص")
        uploaded_pdf = st.file_uploader("ارفع ملف PDF", type=["pdf"])

        if uploaded_pdf is not None:
            if st.button("استخراج النص من PDF", use_container_width=True):
                with st.spinner("جاري استخراج النص من ملف PDF..."):
                    try:
                        extracted = extract_text_from_pdf(uploaded_pdf)
                        if extracted:
                            st.session_state.doc_text = extracted
                            st.success("تم استخراج النص بنجاح!")
                        else:
                            st.warning("لم يتم العثور على نص قابل للقراءة داخل ملف PDF.")
                    except Exception as exc:
                        st.error(f"حدث خطأ أثناء قراءة الملف: {exc}")

        text_input = st.text_area(
            "النص المستخرج أو المدخل",
            value=st.session_state.doc_text,
            height=260,
            placeholder="اكتب أو الصق النص هنا، أو استخرجه من ملف PDF...",
        )
        st.session_state.doc_text = text_input

        summary_style = st.selectbox(
            "أسلوب التلخيص",
            options=["ملخص منظم بنقاط", "ملخص تنفيذي قصير", "شرح مبسط ومفصل"],
        )

        summarize_clicked = st.button(
            "✨ تلخيص النص",
            type="primary",
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_output:
        st.markdown('<div class="doc-card">', unsafe_allow_html=True)
        st.subheader("نتيجة التلخيص")
        if summarize_clicked:
            with st.spinner("جاري إعداد الملخص..."):
                try:
                    summary_result = summarize_text(
                        api_key=api_key,
                        text=st.session_state.doc_text,
                        style=summary_style,
                    )
                    st.markdown(summary_result)
                except Exception as exc:
                    st.error(f"تعذر إتمام التلخيص: {exc}")
        else:
            st.info("ستظهر نتيجة التلخيص هنا بعد الضغط على زر **تلخيص النص**.")
        st.markdown("</div>", unsafe_allow_html=True)

with tab_translate:
    st.markdown('<div class="doc-card">', unsafe_allow_html=True)
    st.subheader("ترجمة النص")

    source_for_translation = st.text_area(
        "النص المراد ترجمته",
        value=st.session_state.doc_text,
        height=200,
        placeholder="أدخل النص هنا للترجمة...",
    )

    target_language = st.selectbox(
        "اللغة المستهدفة",
        options=["العربية", "الإنجليزية", "الفرنسية", "الإسبانية", "الألمانية"],
    )

    if st.button("🌐 ترجمة الآن", type="primary", use_container_width=True):
        with st.spinner("جاري الترجمة..."):
            try:
                translated = translate_text(
                    api_key=api_key,
                    text=source_for_translation,
                    target_language=target_language,
                )
                st.markdown("#### النص المترجم")
                st.write(translated)
            except Exception as exc:
                st.error(f"تعذر إتمام الترجمة: {exc}")
    st.markdown("</div>", unsafe_allow_html=True)