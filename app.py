import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="wide"
)

#load css file
def load_css():
    with open("styles/styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


# Session State
if "history" not in st.session_state:
    st.session_state.history = []

# Title
st.title("🌍 AI Language Translator")
st.caption("Translate text instantly across multiple languages")

# Languages
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Arabic": "ar",
    "Chinese": "zh-CN",
    "Hindi": "hi",
    "Japanese": "ja"
}

# Layout
col1, col2 = st.columns(2)

with col1:

    source_lang = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:

    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys())[1:],
        index=1
    )

# Input
text = st.text_area(
    "Enter Text",
    height=200,
    placeholder="Type something to translate..."
)

st.caption(f"Characters: {len(text)}")

# Buttons
btn1, btn2 = st.columns(2)

translate_clicked = btn1.button("🚀 Translate")
clear_clicked = btn2.button("🗑 Clear")

if clear_clicked:
    st.rerun()

# Translation
if translate_clicked:

    if not text.strip():
        st.warning("Please enter text.")
    else:

        with st.spinner("Translating..."):

            try:

                translated = GoogleTranslator(
                    source=languages[source_lang],
                    target=languages[target_lang]
                ).translate(text)

                st.success("Translation Complete")

                st.subheader("Translated Text")

                st.text_area(
                    "",
                    translated,
                    height=200
                )

                st.code(translated)

                st.session_state.history.append(
                    {
                        "source": source_lang,
                        "target": target_lang,
                        "text": text,
                        "translated": translated
                    }
                )

                try:

                    speech_lang = languages[target_lang]

                    if speech_lang == "zh-CN":
                        speech_lang = "en"

                    tts = gTTS(
                        text=translated,
                        lang=speech_lang
                    )

                    temp_file = tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".mp3"
                    )

                    tts.save(temp_file.name)

                    st.audio(temp_file.name)

                except:
                    st.info(
                        "Audio not available for this language."
                    )

            except Exception as e:

                st.error(f"Translation Error: {e}")

# History
if st.session_state.history:

    st.divider()

    st.subheader("📜 Translation History")

    for item in reversed(st.session_state.history[-5:]):

        with st.expander(
            f"{item['source']} ➜ {item['target']}"
        ):

            st.write("Original:")
            st.write(item["text"])

            st.write("Translated:")
            st.write(item["translated"])