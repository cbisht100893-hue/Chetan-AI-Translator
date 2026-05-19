import streamlit as st
import ollama

# App Configuration
st.set_page_config(page_title="Bisht AI - Private Translator", page_icon="🇯🇵", layout="wide")

# Initialize Session State values to handle input clearing gracefully
if "text_input" not in st.session_state:
    st.session_state.text_input = ""

# App Title Area
st.title("🏯 Bisht AI: Private Japanese Agent")
st.markdown("*System Status:* 🟢 **Running Offline on qwen2.5:1.5b**")

# Sidebar - Your Professional Profile
st.sidebar.title("👨‍💻 Developer Profile")
st.sidebar.write("**Name:** Chetan Singh Bisht")
st.sidebar.write("**Role:** Logistics AI Consultant")
st.sidebar.write("**Ancestry:** Uttarakhand")
st.sidebar.markdown("---")
st.sidebar.info("🔒 This is a Privacy-First AI. No data leaves this computer.")

# Main Input Section - Mapped to session state array for clear workspace stability
user_input = st.text_area("Enter Text (English or Hindi):", 
                          value=st.session_state.text_input,
                          placeholder="e.g., Please ensure the delivery reaches the node by 10 AM.", 
                          height=150,
                          key="current_input")

# Translation Settings layout alignment
col1, col2 = st.columns(2)
with col1:
    category = st.selectbox("Industry Context:", 
                            ["Logistics & Supply Chain", "Business Professional", "General Conversation"])
with col2:
    tone = st.radio("Style/Tone:", ["Polite (Keigo)", "Casual"])

st.markdown("<br>", unsafe_allow_html=True) # Structural gap spacing

# Execution Action Grid Controls
btn_col1, btn_col2 = st.columns(2)

with btn_col2:
    # Quick reset trigger function to instantly scrub inputs
    if st.button("🗑️ Clear Input"):
        st.session_state.text_input = ""
        st.rerun()

with btn_col1:
    if st.button("Translate to Japanese"):
        if user_input:
            with st.spinner('AI Agent is processing...'):
                try:
                    # Keep track of current input string so it doesn't disappear on state redraw
                    st.session_state.text_input = user_input
                    
                    # Optimized System Prompt to prevent the 1.5b model from adding chatty filler
                    system_instruction = (
                        f"You are a professional Japanese translator specializing in {category}. "
                        f"Translate the text to Japanese using a {tone} tone. "
                        "Provide the Japanese script (Kanji/Kana) and the Romaji pronunciation. "
                        "Output ONLY the translation components. Do not include introductory phrases, notes, or explanations."
                    )
                    
                    # Calling the local Qwen 2.5 1.5b model
                    response = ollama.chat(model='qwen2.5:1.5b', messages=[
                        {'role': 'system', 'content': system_instruction},
                        {'role': 'user', 'content': user_input},
                    ])
                    
                    # Displaying Result
                    st.success("Translation Generated Successfully:")
                    st.write(response['message']['content'])
                    
                except Exception as e:
                    st.error(f"Error: Please ensure Ollama is running in the background. {e}")
        else:
            st.warning("Please enter some text to translate.")

# Footer
st.markdown("---")
st.caption("Secure Local AI Solution for Japanese Business | Powered by Chetan AI")
