import streamlit as st

st.set_page_config(
    page_title="Matrix Image App",
    page_icon="🖼️",
    layout="wide"
)

# =========================================
# GLOBAL LANGUAGE
# =========================================
lang = st.session_state.get("language", "Bahasa Indonesia")

# =========================================
# BILINGUAL TEXT
# =========================================
if lang == "Bahasa Indonesia":
    title = "Matrix Transformations App"
    subtitle = "Aplikasi untuk melakukan transformasi citra menggunakan operasi matriks."
    welcome_text = """
Selamat datang di aplikasi transformasi citra berbasis matriks.
"""
    menu_desc = """
### 📌 Navigasi Aplikasi

**🏠 Home**  
Halaman utama yang berisi pengenalan aplikasi dan informasi umum.

**🛠 Tools**  
Menu untuk melakukan berbagai transformasi citra berbasis matriks seperti rotasi, skala, translasi, shearing, refleksi, serta filtering gambar.

**👥 Team**  
Menampilkan daftar anggota kelompok beserta peran masing-masing.

**🌐 Language**  
Mengubah bahasa tampilan aplikasi antara Bahasa Indonesia dan English.
"""
else:
    title = "Matrix Transformations App"
    subtitle = "Application for performing matrix-based image transformations."
    welcome_text = """
Welcome to the matrix-based image transformation application.
"""
    menu_desc = """
### 📌 Navigation Guide

**🏠 Home**  
The main page containing introduction and general information about the app.

**🛠 Tools**  
Section for performing matrix-based image transformations such as rotation, scaling, translation, shearing, reflection, and convolution filtering.

**👥 Team**  
Displays the team members along with their roles.

**🌐 Language**  
Change the application language between English and Indonesian.
"""

# =========================================
# THEME CSS (PINK SOFT)
# =========================================

PRIMARY = "#F7C7DB"
ACCENT = "#D988B9"
SECONDARY = "#A267AC"
BG_LIGHT = "#FFF5FA"
TEXT_DARK = "#523A52"
SHADOW = "0 4px 16px rgba(0,0,0,0.08)"

st.markdown(f"""
<style>
[data-testid="stAppViewContainer"] {{
    background-color: {BG_LIGHT};
}}

.main-title {{
    font-size: 42px;
    text-align: center;
    color: {SECONDARY};
    font-weight: 750;
}}

.sub-text {{
    text-align: center;
    font-size: 18px;
    color: {TEXT_DARK};
}}

.card {{
    background: white;
    padding: 30px;
    border-radius: 18px;
    box-shadow: {SHADOW};
    border: 1px solid #f2e0ec;
    margin-bottom: 20px;
}}
</style>
""", unsafe_allow_html=True)

# =========================================
# PAGE CONTENT
# =========================================

st.markdown(f"<h1 class='main-title'>{title}</h1>", unsafe_allow_html=True)
st.markdown(f"<p class='sub-text'>{subtitle}</p>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)

st.write(welcome_text)

st.markdown(menu_desc, unsafe_allow_html=True)

# OPTIONAL banner (jika ingin)
# st.image("assets/banner.png", use_container_width=False)

st.markdown("</div>", unsafe_allow_html=True)
