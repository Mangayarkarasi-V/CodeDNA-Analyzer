# 🧬 CodeDNA Analyzer

**IBM BOB Hackathon | Powered by watsonx.ai + Granite Model**

---

## Overview

**CodeDNA Analyzer** is an AI-powered platform that transforms **legacy COBOL and Java code** into **intelligent insights**.
It helps developers understand, modernize, and enhance legacy systems using **IBM watsonx.ai Granite models**.

---

## Key Features

* 🔍 **Code Analysis** – Deep structural and logical analysis
* 📘 **Explanation Engine** – Human-readable explanation of code
* ⚡ **Modernization Suggestions** – Improve and refactor legacy code
* 🧪 **Test Case Generation** – Auto-generate test scenarios
* ☕ **COBOL → Java Conversion** – AI-driven modernization
* 🎨 **Interactive UI** – Streamlit-based modern interface

---

## Architecture

```
User Upload → Streamlit UI → watsonx.ai API → Granite Model → AI Output
```

---

## 📂 Project Structure

```
CodeDNA-Analyzer/
│
├── scripts/
│   ├── app.py                # Streamlit UI
│   └── watsonx_test.py      # Backend processing script
│
├── input/                   # Sample COBOL / Java files
│   └── sample.cbl
│
├── output/                  # Generated outputs (auto-created)
│
├── screenshots/             # UI/demo images for README
│
├── .env                     # 🔐 Secrets (DO NOT COMMIT)
├── .gitignore               # Ignore sensitive/unnecessary files
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation

---

## Setup Instructions

### 1 Clone the Repository

```
git clone <your-repo-url>
cd CodeDNA-Analyzer
```

### 2 Install Dependencies

```
pip install -r requirements.txt
```

Or manually:

```
pip install streamlit requests
```

---

### 3 Configure IBM watsonx.ai

Update in `app.py`:

```
API_KEY = "your_ibm_cloud_api_key"
SPACE_ID = "your_deployment_space_id"
```

---

### 4 Run the Application

```
streamlit run scripts/app.py
```

Open in browser:

```
http://localhost:8501
```

---

##  Usage

1. Select input type:

   * COBOL File
   * Java File

2. Upload your file (`.cbl`, `.txt`, `.java`)

3. Click ** Analyze Code**

4. View results:

   * Analysis
   * Explanation
   * Modernization
   * Test Cases
   * Java Conversion (for COBOL)

---

## Screenshots

*Add your images here from the `screenshots/` folder*

---

##  AI Model Used

* **IBM Granite (ibm/granite-3-8b-instruct)**
* Powered by **watsonx.ai**

---

##  Use Cases

* Legacy system modernization
* Code understanding for new developers
* Automated documentation
* Test automation support

---

##  Future Enhancements

* 📊 Visualization dashboards
* 📥 Downloadable reports (PDF/Excel)
* 🔁 Side-by-side COBOL vs Java comparison
* 🌐 Deployment on cloud (IBM Cloud / Streamlit Cloud)

---

## Contributors

* 👤 Mangai Venkata
* 👥 Team (if applicable)

---

## Hackathon Context

Built as part of **IBM BOB Hackathon** to demonstrate the power of **Generative AI in legacy code transformation**.

---

##  License

For hackathon/demo purposes.

---

##  Acknowledgements

* IBM watsonx.ai
* IBM Granite Models
* Streamlit

---

⭐ *If you like this project, give it a star!*
