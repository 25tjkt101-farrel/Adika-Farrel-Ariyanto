import streamlit as st

# ====== CONFIG ======
st.set_page_config(page_title="Kalkulator Persegi Panjang", page_icon="📐")

# ====== CUSTOM CSS ======
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    }
    .result-box {
        padding: 15px;
        border-radius: 10px;
        background-color: #eef2ff;
        font-size: 18px;
        font-weight: 600;
        color: #333;
        border-left: 6px solid #4f46e5;
    }
</style>
""", unsafe_allow_html=True)

# ====== TITLE ======
st.title("📐 Kalkulator Persegi Panjang")
st.write("Hitung **luas** dan **keliling** dengan mudah.")

# ====== INPUT CARD ======
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        panjang = st.number_input("Panjang (cm)", min_value=0.0, step=0.1)
    with col2:
        lebar = st.number_input("Lebar (cm)", min_value=0.0, step=0.1)

    hitung = st.button("Hitung", type="primary")

    st.markdown("</div>", unsafe_allow_html=True)

# ====== OUTPUT ======
if hitung:
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)

    st.markdown("### 🔍 Hasil Perhitungan")
    st.markdown(
        f"""
        <div class="result-box">
        📏 <b>Luas:</b> {luas} cm²<br>
        ➿ <b>Keliling:</b> {keliling} cm
        </div>
        """,
        unsafe_allow_html=True
    )

# ====== FOOTER ======
st.markdown("---")
st.caption("Dibuat dengan ❤️ menggunakan Streamlit")
