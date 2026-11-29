import requests
import zipfile
from pathlib import Path
import sys
url = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
zip_filename = "online+retail+ii.zip"
extract_dir = "./raw"

file_path = Path(f"./{zip_filename}")
temp_file = Path(f"{zip_filename}.part")
raw_path = Path(extract_dir)


def download_file(file_path, temp_file, url, chunk_size=8192, timeout=30):
    if not file_path.is_file():
        try:
            with requests.get(url, stream=True, timeout=timeout) as response:
                response.raise_for_status()
                with open(temp_file, "wb") as f:
                    for chunk in response.iter_content(chunk_size=chunk_size):
                        f.write(chunk)
            temp_file.replace(file_path)
            print("File downloaded")
            return True
        except requests.exceptions.Timeout:
            print("Request Timeout")
            return False
        except Exception as e:
            temp_file.unlink(missing_ok=True)
            print(f"Download failed: {e}")
            return False
    return True


def extract_file(zip_path, extract_to):
    if not zip_path.is_file():
        print(f"Zip file does not exist: {zip_path}")
        return

    extract_to.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zipref:
        zipref.extractall(extract_to)

    print(f"Extracted to {extract_to}")


def delete_file(file_path):
    if file_path.is_file():
        file_path.unlink(missing_ok=True)
        print(f"{file_path.name} was deleted")


def main():
    if not download_file(file_path, temp_file, url):
        sys.exit(1)
    extract_file(file_path, raw_path)
    delete_file(file_path)


if __name__ == "__main__":
    main()

