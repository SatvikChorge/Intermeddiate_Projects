import requests
import os

API_KEY = "AIzaSyCgs3ErNXrUPQcBwscofLTZvovmKhYLIUI"
CX = "e0b8887083bd0424c"
query = input("Enter search term: ")
num_images = int(input("How many images do you want? "))

# Create folder inside your "Intermediate_Projects" directory
base_path = r"C:\Users\My PC\OneDrive\Documents\VsCode\MyWorkspace\Intermediate_Projects"
folder = os.path.join(base_path, query.replace(" ", "_"))
os.makedirs(folder, exist_ok=True)

url = f"https://www.googleapis.com/customsearch/v1?q={query}&cx={CX}&key={API_KEY}&searchType=image"
response = requests.get(url)

print("STATUS CODE:", response.status_code)
print("RAW RESPONSE:", response.text[:500])  # print only first 500 chars

try:
    data = response.json()
except Exception as e:
    print("JSON decode error:", e)
    data = {}

if "items" in data:
    for i, item in enumerate(data["items"][:num_images]):
        img_url = item["link"]
        img_data = requests.get(img_url).content
        with open(f"image_{i+1}.jpg", "wb") as f:
            f.write(img_data)
        print(f"Downloaded image {i+1}")
else:
    print("No images found. Check API key / CX / query.")
    print("DEBUG RESPONSE:", data)

file_path = os.path.join(folder, f"{query}_{i+1}.jpg")

