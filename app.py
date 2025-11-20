import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Argüman Fabrikası AI", page_icon="🎤")

st.title("🎤 Argüman Fabrikası AI")
st.subheader("Sanal Münazara Koçun")

# Sol Menü
api_key = st.sidebar.text_input("OpenAI API Anahtarını Gir:", type="password")
mode = st.selectbox("Mod Seç:", ("Argüman Çürütme", "Jüri Modu", "Mantık Hatası Bulucu"))

# Ana Ekran
user_input = st.text_area("Argümanı buraya yaz:", height=150)

if st.button("Analiz Et"):
    if not api_key:
        st.warning("Lütfen sol taraftan API anahtarını gir.")
    elif not user_input:
        st.warning("Lütfen bir şeyler yaz.")
    else:
        client = OpenAI(api_key=api_key)
        
        system_prompt = "Sen uzman bir münazırsın."
        if mode == "Argüman Çürütme":
            system_prompt += " Verilen argümanı 3 maddede, güçlü örneklerle çürüt."
        elif mode == "Jüri Modu":
            system_prompt += " Bu argümanın ikna ediciliğini 10 üzerinden puanla ve eksiklerini söyle."
        elif mode == "Mantık Hatası Bulucu":
            system_prompt += " Bu metindeki mantıksal safsataları (fallacies) bul ve açıkla."

        try:
            with st.spinner("Yapay Zeka Düşünüyor..."):
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_input}]
                )
                st.success("Cevap:")
                st.write(response.choices[0].message.content)
        except Exception as e:
            st.error(f"Hata: {e}")