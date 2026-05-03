import streamlit as st
import requests
import os
from dotenv import load_dotenv

# ================= LOAD ENV =================
load_dotenv()

API_KEY = os.getenv("API_KEY")
SPACE_ID = os.getenv("SPACE_ID")

IAM_URL = "https://iam.cloud.ibm.com/identity/token"
WATSONX_URL = "https://us-south.ml.cloud.ibm.com/ml/v1/text/generation?version=2023-05-29"

st.set_page_config(page_title="CodeDNA Analyzer", layout="wide")

# ================= UI =================
st.markdown("""
<style>
.block-container {padding-top: 3rem; padding-bottom: 2rem;}
.stApp {background: linear-gradient(135deg,#0f2027,#203a43,#2c5364); color:white;}
h1,h2,h3 {color:#00ffcc !important;}
label,[data-testid="stRadio"] label {color:white !important; font-weight:600;}
.stButton button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    color:white; border-radius:10px;
}
.output-box {
    max-height:400px; overflow-y:auto;
    background:#111; padding:15px;
    border-radius:10px; border:1px solid #444;
}
.footer {text-align:center; margin-top:30px; color:#ccc;}
</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
col1, col2 = st.columns([1,6])
with col1:
    st.image("https://upload.wikimedia.org/wikipedia/commons/5/51/IBM_logo.svg", width=90)
with col2:
    st.markdown("<h1>🧬 CodeDNA Analyzer</h1>", unsafe_allow_html=True)
    st.markdown("IBM BOB Hackathon | watsonx.ai + Granite Model")

st.markdown("### Transforming COBOL & Java into Intelligent Insights")

st.image("https://images.unsplash.com/photo-1518770660439-4636190af475", use_container_width=True)
st.caption("🤖 IBM Granite Model Inspired AI Compute")

# ================= INPUT =================
st.markdown("## 📂 Choose Input Type")

file_type = st.radio(
    "Select what you want to analyze:",
    ["COBOL File", "Java File"],
    horizontal=True
)

uploaded_file = st.file_uploader(
    "Upload your file",
    type=["cbl","txt","java"]
)

code_input = ""

if uploaded_file:
    code_input = uploaded_file.read().decode("utf-8")
    st.text_area("📄 Code Preview", code_input, height=200)

# ================= TOKEN =================
def get_token():
    res = requests.post(
        IAM_URL,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "apikey": API_KEY,
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey"
        }
    )
    data = res.json()

    if "access_token" not in data:
        st.error(f"Token Error: {data}")
        return None

    return data["access_token"]

# ================= CLEAN =================
def clean(text):
    return text.replace("```","").replace('"""',"").strip()

# ================= CALL =================
def call(prompt, token):
    payload = {
        "input": prompt,
        "parameters": {"max_new_tokens": 400},
        "model_id": "ibm/granite-3-8b-instruct",
        "space_id": SPACE_ID
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    res = requests.post(WATSONX_URL, headers=headers, json=payload)
    data = res.json()

    if "results" not in data:
        return f"⚠️ API Error: {data}"

    return clean(data["results"][0]["generated_text"])

# ================= ANALYSIS =================
if st.button("Analyze Code"):

    if not code_input:
        st.warning("⚠️ Please upload a file first")
        st.stop()

    token = get_token()
    if not token:
        st.stop()

    with st.spinner("Analyzing with IBM Granite model..."):

        if file_type == "Java File":

            analysis = call(f"Analyze Java code:\n{code_input}", token)
            explanation = call(f"Explain Java code:\n{code_input}", token)
            improvements = call(f"Improve Java code:\n{code_input}", token)
            testcases = call(f"Generate JUnit test cases:\n{code_input}", token)

            st.success("✅ Java Analysis Completed")

            st.subheader("📊 Analysis")
            st.markdown(f"<div class='output-box'>{analysis}</div>", unsafe_allow_html=True)

            st.subheader("📘 Explanation")
            st.markdown(f"<div class='output-box'>{explanation}</div>", unsafe_allow_html=True)

            st.subheader("⚡ Improvements")
            st.markdown(f"<div class='output-box'>{improvements}</div>", unsafe_allow_html=True)

            st.subheader("🧪 Test Cases")
            st.markdown(f"<div class='output-box'>{testcases}</div>", unsafe_allow_html=True)

        else:

            analysis = call(f"Analyze COBOL code:\n{code_input}", token)
            explanation = call(f"Explain COBOL code:\n{code_input}", token)
            modernization = call(f"Modernize COBOL code:\n{code_input}", token)
            testcases = call(f"Generate test cases:\n{code_input}", token)
            java_code = call(f"Convert COBOL to Java:\n{code_input}", token)

            st.success("✅ COBOL Analysis Completed")

            st.subheader("📊 Analysis")
            st.markdown(f"<div class='output-box'>{analysis}</div>", unsafe_allow_html=True)

            st.subheader("📘 Explanation")
            st.markdown(f"<div class='output-box'>{explanation}</div>", unsafe_allow_html=True)

            st.subheader("⚡ Modernization")
            st.markdown(f"<div class='output-box'>{modernization}</div>", unsafe_allow_html=True)

            st.subheader("🧪 Test Cases")
            st.markdown(f"<div class='output-box'>{testcases}</div>", unsafe_allow_html=True)

            st.subheader("☕ Java Conversion")
            st.code(java_code, language="java")

# ================= FOOTER =================
st.markdown("""
<div class='footer'>
   IBM Hackathon Project | Powered by watsonx.ai + Granite Model
</div>
""", unsafe_allow_html=True)