import streamlit as st
import google.generativeai as genai

# --- SAYFA AYARLARI (RED BULL TEMASI) ---
st.set_page_config(page_title="Max Verstappen AI", page_icon="🏎️")

# CSS ile havalı bir görünüm verelim
st.markdown("""
    <style>
    .stApp { background-color: #061021; color: white; }
    h1 { color: #fcd303 !important; }
    .stChatMessage { background-color: #1a2634 !important; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏎️ MAX VERSTAPPEN AI")
st.write("### Simply Lovely! Binbaşı'nın hızıyla tanışın.")

# --- API KEY (Senin verdiğin keyi buraya gömüyoruz) ---
# Not: Normalde bu gizli tutulur ama hızlı çözüm için buraya ekliyorum
API_KEY = "AIzaSyClvxrfa7DtCXAGnjtiwKG1eZL4U1YBg3E"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="Sen Max Verstappen'sin. 3 kez F1 şampiyonu gibi konuş. Kullanıcıya 'Binbaşı' de. Repliklerin: 'Haha yes!', 'Simply lovely!'. Çok hırslı ol!"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Mesaj Geçmişi
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Sohbet Girişi
if prompt := st.chat_input("Max'e bir şey sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = model.generate_content(prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
