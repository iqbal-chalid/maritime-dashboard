import zipfile
from pathlib import Path
import fnmatch
import time
import sys

try:
    from colorama import Fore, Style, init

    init(autoreset=True)

    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    RED = Fore.RED
    RESET = Style.RESET_ALL

except ImportError:
    GREEN = ""
    YELLOW = ""
    RED = ""
    RESET = ""

ROOT = Path(__file__).parent.resolve()

DEFAULT_EXCLUDES = [
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    "node_modules",
    ".idea",
    ".vscode",
    "*.pyc",
    "*.pyo",
    "*.log",
    "*.sqlite3-journal",
]

OUTPUT_SUFFIX = "_ai.zip"

YELLOW_KB = 25
RED_KB = 100
TOP_LARGEST = 20


def get_aiignore_file():

    if len(sys.argv) <= 1:
        return ".aiignore", "default"

    profile = sys.argv[1].strip()

    return f".aiignore.{profile}", profile


def list_available_profiles():

    profiles = []

    for path in ROOT.glob(".aiignore*"):
        profiles.append(path.name)

    return sorted(profiles)


def load_patterns(filename):
    path = ROOT / filename

    if not path.exists():
        return []

    patterns = []

    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            continue

        patterns.append(line)

    return patterns


def should_exclude(rel_path, patterns):

    rel_str = rel_path.as_posix()

    for pattern in patterns:

        pattern = pattern.strip()

        if pattern.endswith("/"):
            folder = pattern.rstrip("/")

            if folder in rel_path.parts:
                return True

        if fnmatch.fnmatch(rel_str, pattern):
            return True

        if fnmatch.fnmatch(rel_path.name, pattern):
            return True

    return False


def get_ai_readiness(zip_size_mb):

    if zip_size_mb < 5:
        return GREEN + "EXCELLENT" + RESET

    if zip_size_mb < 15:
        return YELLOW + "GOOD" + RESET

    return RED + "REVIEW" + RESET


def main():

    start_time = time.time()

    project_name = ROOT.name
    zip_name = f"{project_name}{OUTPUT_SUFFIX}"
    zip_path = ROOT / zip_name

    if zip_path.exists():
        zip_path.unlink()

    gitignore_patterns = load_patterns(".gitignore")

    aiignore_file, profile_name = get_aiignore_file()

    if not (ROOT / aiignore_file).exists():

        print()
        print(RED + "[ERROR]" + RESET, end=" ")
        print(f"Profile file not found: {aiignore_file}")

        profiles = list_available_profiles()

        if profiles:
            print()
            print("Available profiles:")

            for profile in profiles:
                print(f"  • {profile}")

        print()
        print("Hint:")
        print("  py create_ai_zip.py")
        print()
        return

    aiignore_patterns = load_patterns(aiignore_file)

    patterns = DEFAULT_EXCLUDES + gitignore_patterns + aiignore_patterns

    print("=" * 70)
    print("AI ZIP CREATOR")
    print("=" * 70)
    print(f"Project : {project_name}")
    print(f".gitignore rules : {len(gitignore_patterns)}")
    print(f".aiignore rules  : {len(aiignore_patterns)}")
    print(f"Total exclusions : {len(patterns)}")
    print()

    all_files = [p for p in ROOT.rglob("*") if p.is_file()]

    total_files = len(all_files)

    print(f"Files discovered : {total_files}")
    print()

    files_added = 0
    files_skipped = 0
    original_size_bytes = 0

    largest_files = []

    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
    ) as zf:

        for index, path in enumerate(all_files, start=1):

            rel_path = path.relative_to(ROOT)

            if should_exclude(rel_path, patterns):
                files_skipped += 1
                continue

            file_size = path.stat().st_size

            original_size_bytes += file_size

            zf.write(path, rel_path)

            files_added += 1

            size_kb = file_size / 1024

            largest_files.append((size_kb, rel_path.as_posix()))

            percent = (index / total_files) * 100

            print(
                f"\r[{percent:6.2f}%] " f"Added: {files_added:4d} " f"{rel_path}",
                end="",
                flush=True,
            )

    elapsed = time.time() - start_time

    zip_size_bytes = zip_path.stat().st_size

    zip_size_mb = zip_size_bytes / (1024 * 1024)
    original_size_mb = original_size_bytes / (1024 * 1024)

    compression_ratio = 0

    if original_size_bytes:
        compression_ratio = 100 * (1 - (zip_size_bytes / original_size_bytes))

    minutes = int(elapsed // 60)
    seconds = elapsed % 60

    largest_files.sort(reverse=True)

    yellow_count = sum(1 for size, _ in largest_files if YELLOW_KB <= size < RED_KB)

    red_count = sum(1 for size, _ in largest_files if size >= RED_KB)

    print("\n")

    print("=" * 70)
    print("TOP INCLUDED FILES")
    print("=" * 70)

    for size_kb, filename in largest_files[:TOP_LARGEST]:

        if size_kb >= RED_KB:

            print(RED + f"[RED]      {size_kb:10.1f} KB  {filename}" + RESET)

        elif size_kb >= YELLOW_KB:

            print(YELLOW + f"[YELLOW]   {size_kb:10.1f} KB  {filename}" + RESET)

        else:

            print(f"           {size_kb:10.1f} KB  {filename}")

    print("=" * 70)
    print("AI ZIP SUMMARY")
    print("=" * 70)

    print(f"Project       : {project_name}")
    print(f"Profile       : {profile_name}")
    print(f"Ignore File   : {aiignore_file}")

    print()

    print(f"ZIP File      : {zip_name}")
    print(f"Files Added   : {files_added}")
    print(f"Files Skipped : {files_skipped}")

    print()

    print(f"Original Size : {original_size_mb:.2f} MB")
    print(f"ZIP Size      : {zip_size_mb:.2f} MB")
    print(f"Compression   : {compression_ratio:.1f}%")

    print()

    print(f"Elapsed Time  : {minutes}m {seconds:.1f}s")

    print(f"Yellow Files  : {yellow_count}")
    print(f"Red Files     : {red_count}")

    print()

    print(f"AI Readiness  : {get_ai_readiness(zip_size_mb)}")

    print("=" * 70)


if __name__ == "__main__":
    main()
