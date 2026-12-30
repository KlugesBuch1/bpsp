"""Compares bpsp with a real PSP.

pspautotests holds small programs and what they printed on the hardware. This fetches them next to
this file, runs each and counts the ones whose output is the same to the letter.

    python tests/hardware.py                    all folders below
    python tests/hardware.py cpu threads/mutex  only these
    python tests/hardware.py -v cpu             also names the ones that differ
"""
import shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUITE = HERE / "pspautotests"
COMMIT = "59f23c0475926067c3605a05d9e58ec7d13904f8"
FOLDERS = "cpu threads gpu display ctrl intr io rtc string sysmem misc malloc loader dmac hle".split()
# Counted on their own, so that the first score stays comparable.
MORE = "utility umd power modules audio".split()
BESIDE = "modules font jpeg video audio".split()
DISC = SUITE / "tests/umd/raw_access/raw_access.iso"
EXE = next((p for p in (HERE.parent / "bpsp.exe", HERE.parent / "bpsp") if p.is_file()), None)


def fetch():
    if (SUITE / "tests").is_dir():
        return
    git = ["git", "-C", str(SUITE)]
    subprocess.run(["git", "init", "-q", str(SUITE)], check=True)
    subprocess.run([*git, "fetch", "-q", "--depth", "1", "https://github.com/hrydgard/pspautotests", COMMIT], check=True)
    subprocess.run([*git, "checkout", "-q", "FETCH_HEAD"], check=True)


def lines(data):
    return [l.rstrip() for l in data.decode("utf-8", "replace").replace("\r", "").strip().split("\n")]


def run(prx):
    more = []
    # These were recorded with a disc in the drive.
    if "umd" in prx.parts:
        more = ["--disc", DISC]
    with tempfile.TemporaryDirectory() as tmp:
        # These read the files next to them. In a copy, because what a program changes is saved.
        if any(f in prx.parts for f in BESIDE):
            shutil.copytree(prx.parent, tmp, dirs_exist_ok=True)
            more = ["--root", tmp]
        return subprocess.run([EXE, prx, "--frames", "1200", *more], capture_output=True, timeout=60)


def same(prx):
    try:
        r = run(prx)
    except subprocess.TimeoutExpired:
        return False
    return lines(r.stdout) == lines(prx.with_suffix(".expected").read_bytes())


def main():
    args = [a for a in sys.argv[1:] if a != "-v"]
    if EXE is None:
        sys.exit("Build bpsp first: blood build -o bpsp.exe")
    fetch()
    good = total = 0
    with ThreadPoolExecutor() as pool:
        for folder in args or FOLDERS + MORE:
            if not args and folder == MORE[0]:
                print(f"{'together':10} {good:4} of {total}\n")
                good = total = 0
            found = sorted(p for p in (SUITE / "tests" / folder).rglob("*.prx") if p.with_suffix(".expected").exists())
            results = list(pool.map(same, found))
            print(f"{folder:10} {sum(results):4} of {len(found)}", flush=True)
            if "-v" in sys.argv:
                for p, ok in zip(found, results):
                    if not ok:
                        print("    differs:", p.relative_to(SUITE / "tests").with_suffix("").as_posix())
            good += sum(results)
            total += len(found)
    print(f"{'together':10} {good:4} of {total}")


if __name__ == "__main__":
    main()
