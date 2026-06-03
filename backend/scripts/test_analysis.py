import requests
import json
import os

def test_full_analysis():
    url = "http://127.0.0.1:8000/api/analysis/analyze_files"
    
    old_file_path = os.path.join("sample_docs", "SRS_Version_1_Old.docx")
    new_file_path = os.path.join("sample_docs", "SRS_Version_2_New.docx")
    
    print(f"Uploading files to {url}...")
    
    with open(old_file_path, "rb") as old_f, open(new_file_path, "rb") as new_f:
        files = {
            "old_file": (os.path.basename(old_file_path), old_f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
            "new_file": (os.path.basename(new_file_path), new_f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        }
        data = {
            "complexity_score": 7.5,
            "module": "Authentication",
            "team_size": 4,
            "sprint_velocity": 35
        }
        
        response = requests.post(url, files=files, data=data)
        
        print(f"\nStatus Code: {response.status_code}")
        if response.status_code == 200:
            print("\n----- SUCCESS: AI ANALYSIS REPORT -----")
            results = response.json()
            print(json.dumps(results, indent=2))
        else:
            print("\n----- ERROR -----")
            print(response.text)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    test_full_analysis()
