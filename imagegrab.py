# Short little script to download any content based on extension type from a public repo! 
# !!! ALWAYS MAKE SURE TO ASK PERMISSION BEFORE DOWNLOADING SOMEONE ELSE'S FILES !!!
import os
import requests


# --- CONFIG ---
GITHUB_USER = "USERNAME"
GITHUB_REPO = "REPONAME"
REPO_PATH = "REPO_SPECIFIC_PATH"  # folder(s) inside the repo to search in (or make blank ("") for all content types in entire repo)
BRANCH = "main"               # or 'master'
OUTPUT_DIR = "downloaded_pngs"  # or change to desired name! Folder will generate in your cloned repo folder! 

# --- SCRIPT ---
API_URL = f"https://api.github.com/repos/{GITHUB_USER}/{GITHUB_REPO}/contents/{REPO_PATH}"

def download_pngs(url, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    r = requests.get(url)
    r.raise_for_status()
    for item in r.json():
        if item["type"] == "file" and item["name"].lower().endswith(".png"):   # change .png to desired filetype hereee
            print(f"Downloading {item['name']}...")
            img_data = requests.get(item["download_url"]).content
            with open(os.path.join(output_dir, item["name"]), "wb") as f:
                f.write(img_data)
        elif item["type"] == "dir":
            download_pngs(item["url"], os.path.join(output_dir, item["name"]))

download_pngs(API_URL, OUTPUT_DIR)
print("All PNGs downloaded!")
