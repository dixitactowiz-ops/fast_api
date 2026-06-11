import requests
import json


# file_path = r"C:\Users\dixit.zaveri\Desktop\Tasks\fastapi\finloutput.json"
with open("books.json", "r", encoding="utf-8") as f:
    json_data = json.load(f)

for data in json_data:
    
    res = requests.post("http://localhost:8000/import-dealers/", json=data)
    if res.status_code == 200:
        print("data inserted")
    else:
        print(data.get('title'))
        print(res.status_code)