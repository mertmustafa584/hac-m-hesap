import streamlit as st

st.set_page_config(page_title="Çoruh Gövde Analizi", page_icon="🌲")

st.title("🌲 Çoruh Gövde Analizörü")
st.info("Seksiyon boyunu ve çapları girerek m3 cinsinden hacim hesaplayın.")

# 1. DİP HESABI
st.subheader("1. Dip Kütük (0.3m)")
d03 = st.number_input("d0.3 Çapı (mm):", value=0.0, step=1.0)
v_dip = 0.785 * ((d03/1000)**2) * 0.3

# 2. SEKSİYON HESABI
st.subheader("2. Seksiyonlar")
L_sek = st.number_input("Seksiyon Uzunluğunu Girin (metre):", value=2.0, step=0.1)
girdi = st.text_area("Seksiyon Çaplarını mm olarak girin (Aralarına virgül veya boşluk koyun):")

v_sek = 0
if girdi:
    temiz_girdi = girdi.replace(',', ' ')
    caplar = [float(x) for x in temiz_girdi.split()]
    toplam_kare = sum([(d/1000)**2 for d in caplar])
    v_sek = 0.785 * toplam_kare * L_sek

# 3. UC HESABI
st.subheader("3. Uç Parça")
col1, col2 = st.columns(2)
with col1:
    d_son = st.number_input("En Son Kesit Çapı (mm):", value=0.0, step=1.0)
with col2:
    l_uc = st.number_input("Uç Boyu (m):", value=0.0, step=0.1)

v_uc = (0.785 * ((d_son/1000)**2) * l_uc) / 3

# TOPLAM SONUÇ
st.divider()
v_toplam = v_dip + v_sek + v_uc
st.metric(label="TOPLAM GÖVDE HACMİ (m3)", value=f"{v_toplam:.9f}")

with st.expander("Hesaplama Detaylarını Gör"):
    st.write(f"Seksiyon Boyu Kullanılan: {L_sek} m")
    st.write(f"Vdip: {v_dip:.9f} m3")
    st.write(f"Vseksiyon: {v_sek:.9f} m3")
    st.write(f"Vuç: {v_uc:.9f} m3")
  
