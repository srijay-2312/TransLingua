import streamlit as st
from deep_translator import GoogleTranslator

# Streamlit page config
st.set_page_config(page_title="TransLingua", page_icon="🌍")

st.title("🌍 TransLingua - Language Translator")

# User input
text = st.text_area("Enter text to translate")

# Language list (Google Translator supported)
languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru"
}

source_lang = st.selectbox("Source Language", languages.keys())
target_lang = st.selectbox("Target Language", languages.keys())

# Translate button
if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter text")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.subheader("Translated Text")
            st.success(translated)

        except Exception as e:
            st.error("Translation failed")
            st.exception(e)
