"""Bring the studio files of one week into this folder.   python3 get_week.py 3

It never replaces a file that you already have.
"""
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADDRESS = "https://maryash.github.io/351/week{0}/week{0}.zip"
WITHOUT_FILES = {2, 14}


def download(address: str, target: Path) -> bool:
    """Fetch a file with curl, which Mac and Windows both have. Return False if it is not there."""
    done = subprocess.run([shutil.which("curl") or "curl", "-fsSL", "-o", str(target), address], capture_output=True, text=True)
    if done.returncode == 22:
        return False
    if done.returncode:
        sys.exit(f"The download did not work. Are you connected to the internet?\n{done.stderr.strip()}")
    return True


def unpack(archive: Path, week: int) -> tuple[list[str], list[str]]:
    """Unpack into weekN. Return the names of new files, and of those that were already there."""
    new, kept = [], []
    with zipfile.ZipFile(archive) as box:
        for item in box.infolist():
            path = Path(item.filename)
            if item.is_dir() or path.parts[0] != f"week{week}" or ".." in path.parts:
                continue
            target = HERE / path
            if target.exists():
                kept.append(str(path))
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(box.read(item))
            new.append(str(path))
    return new, kept


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= 14:
        sys.exit("Which week? As in:   python3 get_week.py 3")
    week = int(sys.argv[1])
    if week in WITHOUT_FILES:
        sys.exit(f"Week {week} needs no files. Paper is enough.")
    with tempfile.TemporaryDirectory() as folder:
        archive = Path(folder) / "week.zip"
        if not download(ADDRESS.format(week), archive):
            sys.exit(f"Week {week} is not open yet.")
        new, kept = unpack(archive, week)
    print(f"week{week}: {len(new)} new {'file' if len(new) == 1 else 'files'}" + (f", {len(kept)} left as you had them" if kept else ""))
    print(f"Next:   cd week{week}")


if __name__ == "__main__":
    main()
