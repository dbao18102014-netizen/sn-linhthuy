import os
import streamlit as st
from pyngrok import ngrok

# 1. BẮT BỤC: st.set_page_config phải là lệnh Streamlit đầu tiên
st.set_page_config(
    page_title="Chúc Mừng Sinh Nhật Chị Yêu!", 
    page_icon="💖", 
    layout="centered"
)

# 2. Tự động mở tunnel kết nối ngrok
try:
    public_url = ngrok.connect(8501).public_url
    st.toast(f"🔗 Link gửi cho chị: {public_url}", icon="🚀")
    print("\n" + "=" * 50)
    print(f"👉 LINK GỬI CHO CHỊ BẤM TỪ XA: {public_url}")
    print("=" * 50 + "\n")
except Exception:
    pass

# 3. Giao diện Streamlit
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff5f6 0%, #fde2e4 50%, #fff0f3 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .main-title {
        text-align: center; color: #d80032; font-size: 2.5rem; font-weight: bold;
        text-shadow: 2px 2px 4px rgba(216, 0, 50, 0.2); margin-bottom: 5px;
    }
    .sub-title {
        text-align: center; color: #c1121f; font-size: 1.8rem; font-weight: 600; margin-bottom: 10px;
    }
    .date-badge {
        text-align: center; background-color: #ffb3c1; color: #800020;
        padding: 6px 20px; border-radius: 20px; font-weight: bold;
        display: inline-block; margin: 0 auto 20px auto; font-size: 1.1rem;
    }
    .wish-box {
        background: rgba(255, 255, 255, 0.85); border-radius: 15px; padding: 20px;
        border-left: 5px solid #ff4d6d; box-shadow: 0 5px 15px rgba(0,0,0,0.05); margin-top: 15px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.balloons()

st.markdown(
    '<div class="main-title">✨ CHÚC MƯNG SINH NHẬT ✨</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="sub-title">Đinh Thị Thùy Linh</div>', unsafe_allow_html=True
)
st.markdown(
    '<div style="text-align:center;"><span class="date-badge">🎂 Ngày 28/08</span></div>',
    unsafe_allow_html=True,
)

if os.path.exists("chi_yeu.jpg"):
    st.image("chi_yeu.jpg", caption="Chị yêu xinh đẹp", use_container_width=True)

st.markdown(
    """
    <div style="text-align: center; margin: 20px 0;">
        <h2 style="color: #ff4d6d; font-size: 2rem;">💖 Chúc mừng sinh nhật chị yêu nhé! 💖</h2>
    </div>
""",
    unsafe_allow_html=True,
)

st.write("---")
st.subheader("🎵 Khúc Hát Mừng Sinh Nhật - Phan Đinh Tùng")
st.video("https://www.youtube.com/watch?v=Wu8NeFXaoOc")

if st.button("🎁 Bấm vào đây để mở thiệp chúc mừng lộng lẫy!"):
    st.snow()
    st.markdown(
        """
        <div class="wish-box">
            <h3 style="color: #c1121f; margin-top:0;">🌟 Lời chúc từ em trai:</h3>
            <p style="font-size: 1.15rem; line-height: 1.6; color: #333;">
                Chúc chị yêu tuổi mới luôn luôn xinh đẹp, rạng rỡ, ngày càng trẻ trung và gặp thật nhiều may mắn trong cuộc sống! 🌸<br><br>
                Chúc chị luôn vạn sự như ý, công việc thuận lợi và luôn là cô gái hạnh phúc nhất. Cảm ơn chị vì luôn yêu thương và nuông chiều em! ✨🥰
            </p>
        </div>
    """,
        unsafe_allow_html=True,
    )