from google import genai
from google.genai import types

MODEL_NAME = "gemini-3.8-flash"


def _get_client(api_key: str) -> genai.Client:
    cleaned_key = (api_key or "").strip()
    if not cleaned_key:
        raise ValueError("يرجى إدخال مفتاح Gemini API أولاً.")
    return genai.Client(api_key=cleaned_key)


def summarize_text(api_key: str, text: str, style: str = "ملخص منظم بنقاط") -> str:
    """يلخص النص باللغة العربية بأسلوب واضح ومنظم."""
    if not (text or "").strip():
        raise ValueError("لا يوجد نص متاح للتلخيص.")

    client = _get_client(api_key)
    prompt = (
        f"أنت مساعد ذكي متخصص في تلخيص المستندات بدقة واحترافية.\n"
        f"لخّص النص التالي باللغة العربية الفصحى الواضحة وبالأسلوب المطلوب: {style}.\n"
        f"حافظ على الأفكار الجوهرية والأرقام المهمة دون إضافة معلومات من خارج النص.\n\n"
        f"النص:\n{text}"
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.3),
    )
    return (response.text or "").strip()


def translate_text(api_key: str, text: str, target_language: str) -> str:
    """يترجم النص إلى اللغة المستهدفة مع الحفاظ على المعنى والسياق."""
    if not (text or "").strip():
        raise ValueError("لا يوجد نص متاح للترجمة.")

    client = _get_client(api_key)
    prompt = (
        f"أنت مترجم محترف.\n"
        f"ترجم النص التالي إلى اللغة: {target_language}.\n"
        f"حافظ على المعنى الدقيق والأسلوب الطبيعي والتنسيق قدر الإمكان، وقدم الترجمة فقط دون مقدمات طويلة.\n\n"
        f"النص:\n{text}"
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.3),
    )
    return (response.text or "").strip()