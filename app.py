
import streamlit as st
from google import genai
from google.genai import types

MODEL_ID = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="AgroSathi",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 AgroSathi")
st.subheader("Your Smart Farming Assistant")
st.write(
    "Practical AI-powered farming guidance "
    "for small-scale farmers in Gujarat."
)

st.sidebar.header("Settings")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
    st.sidebar.success("API key configured securely.")
except Exception:
    api_key = st.sidebar.text_input(
        "Enter your Gemini API key",
        type="password"
    )
)

language = st.selectbox(
    "Choose your preferred language",
    ["English", "Gujarati", "Hindi"]
)

st.info(
    "AgroSathi focuses on sustainable farming, "
    "soil health and water conservation."
)

question = st.text_area(
    "Ask AgroSathi your farming question:",
    placeholder="Example: How can I improve soil health in my groundnut field?",
    height=120
)

if st.button("Get Farming Advice", type="primary"):
    if not api_key:
        st.warning("Please enter your Gemini API key in the sidebar.")

    elif not question.strip():
        st.warning("Please enter a farming question.")

    else:
        prompt = f"""
You are AgroSathi, an AI farming assistant
for small-scale farmers in Gujarat, India.

Answer in {language}.

Farmer's question:
{question}

Give simple, structured and practical advice.

Use these headings:
1. Understanding the Problem
2. Recommended Actions
3. How These Actions Help
4. Important Precautions

Do not invent government schemes or guarantee results.
Avoid unsupported statistics or exact percentage claims.
Do not guess fertiliser quantities or pesticide dosages.
Do not recommend irrigation only at fixed crop stages.
Consider rainfall, soil moisture and local conditions.
Mention when soil testing or local agricultural
expert advice is needed.Mention when soil testing or local agricultural
expert advice is needed.
"""

        try:
            with st.spinner("AgroSathi is preparing your advice..."):
                client = genai.Client(api_key=api_key)

                response = client.models.generate_content(
                    model=MODEL_ID,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.4,
                        max_output_tokens=800
                    )
                )

                st.success("Your farming advice is ready!")
                st.markdown(response.text or "No response was returned.")

        except Exception as error:
            st.error(f"Something went wrong: {error}")

st.divider()
st.caption(
    "AgroSathi | Generative AI Farming Assistant | Gujarat"
)
st.caption(
    "AI-generated advice should be checked with local "
    "agricultural experts before making important farm decisions."
)
