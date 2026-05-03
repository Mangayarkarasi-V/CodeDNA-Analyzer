import requests
import os
from dotenv import load_dotenv

# ================= LOAD ENV =================
load_dotenv()

API_KEY = os.getenv("API_KEY")
SPACE_ID = os.getenv("SPACE_ID")

IAM_URL = "https://iam.cloud.ibm.com/identity/token"
WATSONX_URL = "https://us-south.ml.cloud.ibm.com/ml/v1/text/generation?version=2023-05-29"

# ================= TOKEN =================
def get_token():
    res = requests.post(
        IAM_URL,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
            "apikey": API_KEY
        }
    )

    data = res.json()

    if "access_token" not in data:
        print("Token Error:", data)
        return None

    return data["access_token"]

# ================= READ FILE =================
def read_file():
    with open("input/legacy_customer_processing.cbl") as f:
        return f.read()

# ================= CALL MODEL =================
def call_model(prompt, token):
    payload = {
        "input": prompt,
        "parameters": {"max_new_tokens": 300},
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

    return data["results"][0]["generated_text"]

# ================= SAVE =================
def save_file(name, content):
    os.makedirs("output", exist_ok=True)
    with open(f"output/{name}.txt", "w", encoding="utf-8") as f:
        f.write(content)

# ================= MAIN =================
def main():
    print("Getting token...")
    token = get_token()

    if not token:
        return

    code = read_file()

    print("Generating outputs...")

    save_file("explanation", call_model(f"Explain COBOL code:\n{code}", token))
    save_file("analysis", call_model(f"Analyze COBOL code:\n{code}", token))
    save_file("modernization", call_model(f"Modernize COBOL:\n{code}", token))
    save_file("testcases", call_model(f"Generate test cases:\n{code}", token))

    print("ALL FILES GENERATED SUCCESSFULLY!")

if __name__ == "__main__":
    main()