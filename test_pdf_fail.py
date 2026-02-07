import requests
import os

def test_analyze_fake_pdf():
    url = "http://127.0.0.1:8000/analyze"
    file_path = "sample.txt"
    # We will send this file but call it "sample.pdf" so the backend tries to parse it as PDF
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    try:
        with open(file_path, "rb") as f:
            files = {"file": ("sample.pdf", f, "application/pdf")}
            print(f"Sending request to {url} with fake PDF...")
            response = requests.post(url, files=files)
            
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    test_analyze_fake_pdf()
