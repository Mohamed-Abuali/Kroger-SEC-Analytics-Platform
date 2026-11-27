import requests
import zipfile
from pathlib import Path



url="https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
zip_filename="online+retail+ii.zip" 
extract_file='./raw'


with requests.get(url,stream=True) as response:
    response.raise_for_status()
    with open(zip_filename,"wb")as f:
        for chunck in response.iter_content(chunk_size=8192):
            f.write(chunck)

print("Dataset {zipfile} dowaloded to {extract_file}:")

with zipfile.ZipFile(zip_filename,"r") as zipref:
    zipref.extractall(extract_file)

print(f"Extracted to {extract_file}")

file_path = Path(f"./{zip_filename}")
file_path.unlink(missing_ok=True)
print(f"{zip_filename} was deleted")

