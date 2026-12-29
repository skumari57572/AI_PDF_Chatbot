




import streamlit as st

st.set_page_config(
    page_title="AI PDF Chatbot",
    page_icon="📚"
)

st.title("📚 AI PDF Chatbot")

st.write("Welcome to AI PDF Chatbot")

st.header("Upload Your PDF")

pdf = st.file_uploader(
    "Choose your PDF file",
    type=["pdf"]
)

if pdf is not None:
    st.success("PDF uploaded successfully!")
    st.write("File Name:", pdf.name)
    st.write("File Size:", pdf.size, "bytes")
else:
    st.info("Please upload your PDF.")
