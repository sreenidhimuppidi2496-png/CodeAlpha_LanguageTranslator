import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

st.set_page_config(
    page_title="Smart AI Translator",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Language Translation Tool")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Tamil": "ta"
}

st.sidebar.header("⚙ Translation Settings")

input_lang = st.sidebar.selectbox(
    "Select Input Language",
    languages.keys()
)

output_lang = st.sidebar.selectbox(
    "Select Output Language",
    languages.keys()
)

option = st.radio(
    "Choose Input Type",
    ["Text Input", "File Upload"]
)

text = ""

if option == "Text Input":

    text = st.text_area(
        "✍ Enter Text",
        height=200
    )

if option == "File Upload":

    uploaded_file = st.file_uploader(
        "📄 Upload Text File",
        type=["txt"]
    )

    if uploaded_file is not None:

        text = uploaded_file.read().decode("utf-8")

        st.subheader("📘 File Content")

        st.write(text)

st.info(f"Characters Typed: {len(text)}")

if st.button("🌐 Translate"):

    if text:

        translated = GoogleTranslator(
            source=languages[input_lang],
            target=languages[output_lang]
        ).translate(text)

        st.success("✅ Translation Completed")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📥 Input Text")

            st.write(text)

        with col2:

            st.subheader("📤 Translated Text")

            st.write(translated)

        tts = gTTS(
            text=translated,
            lang=languages[output_lang]
        )

        tts.save("translated_audio.mp3")

        audio_file = open("translated_audio.mp3", "rb")

        st.subheader("🔊 Voice Output")

        st.audio(audio_file.read())

        if "history" not in st.session_state:

            st.session_state.history = []

        st.session_state.history.append({
            "input": text,
            "output": translated
        })

    else:

        st.warning("⚠ Please enter text or upload file")

with st.expander("📜 Translation History"):

    if "history" in st.session_state:

        for item in st.session_state.history:

            st.write("Input:", item["input"])

            st.write("Output:", item["output"])

            st.write("------------------------")