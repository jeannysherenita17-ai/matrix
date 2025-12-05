import streamlit as st
import numpy as np
from PIL import Image
import cv2

# ================================
# GET LANGUAGE
# ================================
lang = st.session_state.get("language", "Bahasa Indonesia")

# ================================
# BILINGUAL TEXT
# ================================
TEXT = {
    "id": {
        "title": "🛠 Tools Transformasi Citra",
        "desc": "Gunakan tools ini untuk menerapkan transformasi matriks dan filter konvolusi.",
        "upload": "Upload gambar (jpg/png)",
        "need_img": "Silakan upload gambar terlebih dahulu.",
        "choose": "Pilih Jenis Transformasi",
        "apply": "Terapkan Transformasi",
        "original": "Gambar Asli",
        "result": "Hasil Transformasi",
    },
    "en": {
        "title": "🛠 Image Transformation Tools",
        "desc": "Use these tools to apply matrix transformations and convolution filters.",
        "upload": "Upload image (jpg/png)",
        "need_img": "Please upload an image first.",
        "choose": "Select Transformation",
        "apply": "Apply Transformation",
        "original": "Original Image",
        "result": "Transformed Output",
    }
}

T = TEXT["id"] if lang == "Bahasa Indonesia" else TEXT["en"]


# ================================
# PAGE TITLE
# ================================
st.markdown(f"<h2 style='color:#A267AC; font-weight:750;'>{T['title']}</h2>", unsafe_allow_html=True)
st.write(T["desc"])


# ================================
# UPLOAD
# ================================
st.markdown("<div class='card'>", unsafe_allow_html=True)
uploaded = st.file_uploader(T["upload"], type=["jpg", "jpeg", "png"])

if not uploaded:
    st.info(T["need_img"])
    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

pil_img = Image.open(uploaded).convert("RGB")
cv_img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
h, w = cv_img.shape[:2]

st.markdown("</div>", unsafe_allow_html=True)


# ================================
# LAYOUT: LEFT PANEL / RIGHT PREVIEW
# ================================
left, right = st.columns([1, 1.3])

# ================================
# LEFT PANEL
# ================================
with left:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader(T["choose"])

    tool = st.selectbox(
        "",
        [
            "Translation",
            "Scaling",
            "Rotation",
            "Shearing",
            "Reflection",
            "Blur (Convolution)",
            "Sharpen (Convolution)",
            "Background Removal (HSV)"
        ]
    )

    params = {}
    st.markdown("---")

    if tool == "Translation":
        params["tx"] = st.slider("Shift X", -w, w, 0)
        params["ty"] = st.slider("Shift Y", -h, h, 0)

    elif tool == "Scaling":
        params["sx"] = st.slider("Scale X", 0.1, 3.0, 1.0)
        params["sy"] = st.slider("Scale Y", 0.1, 3.0, 1.0)

    elif tool == "Rotation":
        params["angle"] = st.slider("Angle (°)", -360, 360, 0)

    elif tool == "Shearing":
        params["shx"] = st.slider("Shear X", -2.0, 2.0, 0.0)
        params["shy"] = st.slider("Shear Y", -2.0, 2.0, 0.0)

    elif tool == "Reflection":
        params["axis"] = st.selectbox("Reflect Over:", ["x", "y", "y = x"])

    elif tool == "Background Removal (HSV)":
        params["h_min"] = st.slider("H min", 0, 179, 0)
        params["h_max"] = st.slider("H max", 0, 179, 179)
        params["s_min"] = st.slider("S min", 0, 255, 0)
        params["s_max"] = st.slider("S max", 0, 255, 255)
        params["v_min"] = st.slider("V min", 0, 255, 0)
        params["v_max"] = st.slider("V max", 0, 255, 255)

    apply = st.button(T["apply"])
    st.markdown("</div>", unsafe_allow_html=True)


# ================================
# RIGHT PANEL — BEFORE → AFTER
# ================================
with right:

    # CARD: original & result
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Preview")

    # TWO ROWS — more tidy than side-by-side
    st.markdown(f"<h4 style='color:#A267AC; margin-top:10px;'>{T['original']}</h4>", unsafe_allow_html=True)
    st.image(pil_img, use_container_width=False, width=350)

    result = cv_img.copy()

    if apply:
        # TRANSLATION
        if tool == "Translation":
            M = np.float32([[1, 0, params["tx"]], [0, 1, params["ty"]]])
            result = cv2.warpAffine(result, M, (w, h))
            kernel_show = M

        # SCALING
        elif tool == "Scaling":
            cx, cy = w/2, h/2
            sx, sy = params["sx"], params["sy"]
            M = np.float32([[sx,0,cx-sx*cx],[0,sy,cy-sy*cy]])
            result = cv2.warpAffine(result, M, (w, h))
            kernel_show = M

        # ROTATION
        elif tool == "Rotation":
            M = cv2.getRotationMatrix2D((w/2,h/2), params["angle"], 1)
            result = cv2.warpAffine(result, M, (w,h))
            kernel_show = M

        # SHEARING
        elif tool == "Shearing":
            M = np.float32([[1, params["shx"], 0], [params["shy"], 1, 0]])
            result = cv2.warpAffine(result, M, (w,h))
            kernel_show = M

        # REFLECTION
        elif tool == "Reflection":
            if params["axis"] == "x":
                M = np.float32([[1,0,0],[0,-1,h]])
            elif params["axis"] == "y":
                M = np.float32([[-1,0,w],[0,1,0]])
            else:
                result = cv2.transpose(result)
                kernel_show = "Transpose (y = x)"
                M = None
            if M is not None:
                result = cv2.warpAffine(result, M, (w,h))
                kernel_show = M

        # BLUR
        elif tool == "Blur (Convolution)":
            M = np.ones((5,5), np.float32) / 25
            result = cv2.filter2D(result, -1, M)
            kernel_show = M

        # SHARPEN
        elif tool == "Sharpen (Convolution)":
            M = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
            result = cv2.filter2D(result, -1, M)
            kernel_show = M

        # BACKGROUND REMOVAL
        elif tool == "Background Removal (HSV)":
            hsv = cv2.cvtColor(result, cv2.COLOR_BGR2HSV)
            lower = np.array([params["h_min"], params["s_min"], params["v_min"]])
            upper = np.array([params["h_max"], params["s_max"], params["v_max"]])
            mask = cv2.inRange(hsv, lower, upper)
            result = cv2.bitwise_and(result, result, mask=cv2.bitwise_not(mask))
            kernel_show = None

        # RESULT
        st.markdown(f"<h4 style='color:#A267AC; margin-top:25px;'>{T['result']}</h4>", unsafe_allow_html=True)
        st.image(
            Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB)),
            use_container_width=False,
            width=350
        )

        # KERNEL / MATRIX
        if kernel_show is not None:
            st.markdown("<br><h4 style='color:#6c4b82;'>Matrix / Kernel Used:</h4>", unsafe_allow_html=True)
            st.code(str(kernel_show))

        # DOWNLOAD
        out_bytes = cv2.imencode(".png", result)[1].tobytes()
        st.download_button("Download Result", out_bytes, "result.png", "image/png")

    st.markdown("</div>", unsafe_allow_html=True)
