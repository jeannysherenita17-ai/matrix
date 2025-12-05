import streamlit as st

st.title("Language Settings")

# Default language
if "language" not in st.session_state:
    st.session_state["language"] = "Bahasa Indonesia"

# Radio selection
lang = st.radio(
    "Select language:",
    ["Bahasa Indonesia", "English"],
    index=0 if st.session_state["language"] == "Bahasa Indonesia" else 1
)

# Update & REFRESH
if lang != st.session_state["language"]:
    st.session_state["language"] = lang
    st.success(f"Language changed to: {lang}")
    st.rerun()  # <--- BARIS PALING PENTING
else:
    st.success(f"Language set to: {lang}")
