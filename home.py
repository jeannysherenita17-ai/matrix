import streamlit as st

# Ambil bahasa
lang = st.session_state.get("language", "Bahasa Indonesia")

# Bilingual text
if lang == "Bahasa Indonesia":
    title = "Beranda"
    subtitle = "Aplikasi untuk melakukan transformasi citra menggunakan operasi matriks."
    about_title = "✨ Tentang Aplikasi"
    about_text = """
Aplikasi ini dibuat untuk mendemonstrasikan berbagai transformasi citra berbasis matriks 
seperti translasi, rotasi, skala, shearing, dan refleksi. Selain itu, aplikasi ini menyediakan 
fitur filtering menggunakan operasi konvolusi seperti blur dan sharpen.
    """
else:
    title = "Home"
    subtitle = "Application for image transformation using matrix operations."
    about_title = "✨ About This Application"
    about_text = """
This application demonstrates several matrix-based image transformations such as translation,
rotation, scaling, shearing, and reflection. It also includes image filtering using convolution 
operations such as blur and sharpen.
    """

# UI
st.markdown(f"<h1 class='main-title'>{title}</h1>", unsafe_allow_html=True)
st.markdown(f"<p class='sub-text'>{subtitle}</p>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)

st.markdown(f"""
<h3 style='color:#A267AC; font-weight:600;'>{about_title}</h3>
<p style='color:#523A52; font-size:17px; line-height:1.5;'>
{about_text}
</p>
""", unsafe_allow_html=True)

st.image("assets/banner.png", use_container_width=False)

st.markdown("</div>", unsafe_allow_html=True)
