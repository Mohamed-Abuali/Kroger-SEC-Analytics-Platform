import requests
import zipfile
from pathlib import Path



url="https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
zip_filename="online+retail+ii.zip" 
extract_file='./raw'
file_path = Path(f"./{zip_filename}")
raw_path = Path(f"./{extract_file}")

try:
    if file_path.is_file():
        print("file exist")
    else:
        with requests.get(url,stream=True,timeout=30) as response:
            response.raise_for_status()
            with open(zip_filename,"wb")as f:
                for chunck in response.iter_content(chunk_size=8192):
                    f.write(chunck)

    print("Dataset {zipfile} dowaloded to {extract_file}:")
except requests.exceptions.Timeout:
    print("Request Timeout")


with zipfile.ZipFile(zip_filename,"r") as zipref:
    if raw_path.exists():
        zipref.extractall(extract_file)
    else:
        raw_path.mkdir(parents=True, exist_ok=True)
        zipref.extractall(extract_file)

print(f"Extracted to {extract_file}")


file_path.unlink(missing_ok=True)
print(f"{zip_filename} was deleted")

