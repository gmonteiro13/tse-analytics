import os
import zipfile
import shutil
from tqdm import tqdm
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data"

class ExtractFromZip:
    def __init__(self, zip_file_path, extract_to):
        self.zip_file_path = zip_file_path
        self.extract_to = extract_to

    def extract(self):
        if not os.path.exists(self.zip_file_path):
            raise FileNotFoundError(f"O arquivo ZIP '{self.zip_file_path}' não existe.")
        if not os.path.exists(self.extract_to):
            os.makedirs(self.extract_to)
        # extract into a folder named after the zip file (without .zip)
        zip_base = Path(self.zip_file_path).stem
        target_dir = Path(self.extract_to) / zip_base
        target_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(self.zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(target_dir)
    
    def extract_year(self, year):
        year_str = str(year)
        year_extract_path = Path(self.extract_to) / year_str
        if not year_extract_path.exists():
            year_extract_path.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(self.zip_file_path, 'r') as zip_ref:
            for member in zip_ref.namelist():
                if not member.startswith(year_str + '/'):
                    continue
                rel_path = member[len(year_str) + 1:]
                if not rel_path or rel_path.endswith('/'):
                    continue
                # place file into folder named after the (trimmed) stem
                file_name = Path(rel_path).name
                stem = Path(file_name).stem
                # trim trailing _XX where XX is two letters (state suffix)
                import re
                m = re.match(r"^(.+?)_[A-Za-z]{2}$", stem)
                folder_stem = m.group(1) if m else stem
                target = year_extract_path / folder_stem / file_name
                target.parent.mkdir(parents=True, exist_ok=True)
                with zip_ref.open(member) as src, open(target, 'wb') as dst:
                    shutil.copyfileobj(src, dst)
    
    def extract_all_years(self, years):
        for year in tqdm(years, desc="Extraindo anos"):
            self.extract_year(year)