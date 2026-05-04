import streamlit as st
import PyPDF2
import io
import os
from google import genai
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="A.I report critiquer", layout="centered")

def set_bg_and_glass(image_url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: linear-gradient(rgba(0,0,0,0.25), rgba(0,0,0,0.25)),
                        url("{image_url}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        /* Main container glass effect */
        .block-container {{
            background: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border-radius: 20px;
            border: 1px solid rgba(255,255,255,0.25);
            box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        }}

        header {{
            background-color: transparent !important;
        }}

        .stApp > header {{
           background-color: transparent;
        }}

        .css-18e3th9 {{
          padding-top: 0.5rem;
        }}

        /* Optional: style buttons */
        .stButton>button {{
            background: rgba(255,255,255,0.15);
            color: white;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.3);
        }}

        .stFileUploader {{
            background: rgba(255,255,255,0.08);
            border: 1px solid rgba(255,255,255,0.25);
            border-radius: 12px;
            padding: 1rem;
            color: white;
        }}

        /* Drag & drop area */
        .stFileUploader > div {{
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
        }}

        /* Upload button */
        .stFileUploader button {{
            background: rgba(255,255,255,0.15) !important;
            color: grey !important;
            border-radius: 8px !important;
            border: 1px solid rgba(255,255,255,0.3) !important;
        }}

        /* Text inside uploader */
        .stFileUploader label {{
            color: grey !important;
        }}

        /* Optional: input fields */
        .stTextInput input {{
            background: rgba(255,255,255,0.10) !important;
            color: green !important;
            border: 1px solid rgba(255,255,255,0.25) !important;
            border-radius: 8px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

# Call it
set_bg_and_glass(
"https://images.unsplash.com/vector-1767196283815-894b82c5a8ea?q=80&w=1920&auto=format&fit=crop"
)

st.title("AI report critiquer")
st.markdown("Upload your academic report and get A.I powered feedback tailored to your needs!")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

if not GEMINI_API_KEY:
    st.error("Missing API key in .env file")
    st.stop()

upload_file = st.file_uploader("Upload your report(PDF or TXT)", type=["pdf", "txt"])
report_title = st.text_input("Enter the title of your academic report(optional)")

analyze = st.button("Analyse report")

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() +"\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

if analyze and upload_file:
    try:
        file_content = extract_text_from_file(upload_file)

        if not file_content.strip():
            st.error("File does not have any content\nPlease reupload or choose another file")
            st.stop()

        prompt = f"""Please analyze this report and give constructive feedback.

Output:
1. Summary
2. Strengths
3. Weaknesses
4. Evaluation (Clarity, Method, Evidence, Logic)
5. Improvements for {report_title if report_title else 'general academic report'}
6. Overall score

Report content:
{file_content}

Be concise, structured, and specific.
"""

        response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

        st.markdown("### Analysis Results")
        st.markdown(response.text)

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")