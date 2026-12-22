"""Local offline builder for one pinned MindTheGapps archive."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZipFile
from xml.etree import ElementTree

TEMPLATE = Path(__file__).resolve().parent / "template"
SOURCE = "3e4cbb79d9b5caf74ebbbfaacf2097a59c48ad9432eaeff4c879842fda3bbd75"
APEX = "system/product/apex/com.google.android.gmssystem.prodvic.apex"


def check(file, expected):
    with file.open("rb") as handle:
        if hashlib.file_digest(handle, "sha256").hexdigest() != expected:
            raise ValueError(f"SHA-256 mismatch: {file.name}")


def extract(archive, member, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with archive.open(member) as src, target.open("xb") as dst:
        shutil.copyfileobj(src, dst)


def build(source):
    check(source, SOURCE)
    output = Path("dist/Andarium-GApps-v0.1.zip")
    output.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        work = Path(tmp).resolve()
        root = work / "module"
        shutil.copytree(TEMPLATE, root)
        files = ["module.prop", "customize.sh", "system.prop", "checksums.txt"]
        with ZipFile(source) as archive:
            extract(archive, APEX, work / "gms.apex")
            with ZipFile(work / "gms.apex") as apex:
                extract(apex, "apex_payload.img", work / "payload.img")
            payload = work / "payload"
            subprocess.run(["fsck.erofs", f"--extract={payload}",
                            str(work / "payload.img")], check=True)
            for line in (root / "checksums.txt").read_text().splitlines():
                digest, name = line.split()
                dest = root / name
                if name in archive.namelist():
                    extract(archive, name, dest)
                else:
                    matches = list(payload.rglob(dest.name))
                    if len(matches) != 1:
                        raise ValueError(f"Expected one APEX file: {dest.name}")
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(matches[0], dest)
                check(dest, digest)
                if dest.suffix == ".xml":
                    ElementTree.parse(dest)
                else:
                    with ZipFile(dest) as apk:
                        apk.getinfo("AndroidManifest.xml")
                        if apk.testzip():
                            raise ValueError(f"Corrupt APK: {name}")
                files.append(name)
        result = work / "module.zip"
        with ZipFile(result, "w") as package:
            for name in sorted(files):
                package.write(root / name, name)
        with ZipFile(result) as package:
            if package.testzip():
                raise ValueError("ZIP verification failed")
        result.replace(output)
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    build(parser.parse_args().source)
