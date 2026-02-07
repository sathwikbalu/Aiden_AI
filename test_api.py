import requests
import os

def test_analyze():
    url = "http://127.0.0.1:8000/analyze"
    file_path = "sample.txt"
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    try:
        with open(file_path, "rb") as f:
            files = {"file": (os.path.basename(file_path), f, "text/plain")}
            print(f"Sending request to {url} with {file_path}...")
            response = requests.post(url, files=files)
            
        if response.status_code == 200:
            print("Success!")
            data = response.json()
            print("\n=== SUMMARY ===")
            print(data.get("summary"))
            
            print("\n=== ACTION ITEMS ===")
            for item in data.get("action_items", []):
                print(f"- {item}")
                
            print("\n=== RISKS ===")
            for item in data.get("risks", []):
                print(f"- {item}")
        else:
            print(f"Failed with status code: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to server. Is it running?")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    test_analyze()
