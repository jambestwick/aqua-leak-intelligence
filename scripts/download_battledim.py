"""Download public CC BY 4.0 benchmark files from Zenodo DOI 10.5281/zenodo.4017659."""
import hashlib
from pathlib import Path
from urllib.request import urlopen
import shutil

FILES = {
    "2018_SCADA_Pressures.csv": "d389d8541350c19ff0bfc6b80f246d35",
    "2019_SCADA_Pressures.csv": "5ea1e46d3f2f0a89a3f98d6fd39a851d",
    "2018_Leakages.csv": "c2c5fab90420da44f02e29775050abfe",
    "2019_Leakages.csv": "e1f0a43683813a90a9fec8562dde599b",
    "L-TOWN.inp": "bfbb16b8b463e0576200ba6ad360f68e"
}

def download(root=Path("data/battledim")):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    for name, expected in FILES.items():
        target = root / name
        if target.exists() and hashlib.md5(target.read_bytes()).hexdigest() == expected:
            continue
        temporary = target.with_suffix(target.suffix + ".part")
        try:
            with urlopen("https://zenodo.org/records/4017659/files/" + name + "?download=1", timeout=120) as source, temporary.open("wb") as out:
                shutil.copyfileobj(source, out)
            if hashlib.md5(temporary.read_bytes()).hexdigest() != expected:
                raise ValueError(f"Publisher checksum mismatch: {name}")
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)
        print(name, target.stat().st_size, expected)

if __name__ == "__main__":
    download()
