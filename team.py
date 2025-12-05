import streamlit as st

# ===================================
# GET LANGUAGE SETTING
# ===================================
lang = st.session_state.get("language", "Bahasa Indonesia")

# ===================================
# BILINGUAL TEXT
# ===================================
TEXT = {
    "id": {
        "title": "Anggota Tim",
        "roles": {
            "dev": "Developer",
            "res": "Researcher",
            "des": "Designer",
        }
    },
    "en": {
        "title": "Team Members",
        "roles": {
            "dev": "Developer",
            "res": "Researcher",
            "des": "Designer",
        }
    }
}

T = TEXT["id"] if lang == "Bahasa Indonesia" else TEXT["en"]

# ===================================
# PAGE TITLE
# ===================================
st.title(T["title"])

# ===================================
# TEAM LAYOUT (same as your original)
# ===================================
col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/jeanny.jpg", use_container_width=True)
    st.subheader("Jeanny Sherenita")
    st.text(T["roles"]["dev"])

with col2:
    st.image("assets/lasmaida.jpg", use_container_width=True)
    st.subheader("Lasmaida Harianja")
    st.text(T["roles"]["res"])

with col3:
    st.image("assets/mutia.jpg", use_container_width=True)
    st.subheader("Mutia Anggraini")
    st.text(T["roles"]["des"])
