"""Track explicit human confirmations for a committed Git comparison."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

def git(*args):
    return subprocess.check_output(["git", *args])

def resolve(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref+"^{commit}").decode().strip()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", help="Stable PR or branch identifier")
    parser.add_argument("base")
    parser.add_argument("head")
    parser.add_argument("--confirm", nargs="+", metavar="PATH")
    parser.add_argument("--snapshot", help="Required for confirmation")
    args = parser.parse_args()
    head, base = resolve(args.head), resolve(args.base)
    bases = git("merge-base", "--all", base, head).decode().splitlines()
    if len(bases) != 1:
        parser.error("Ambiguous merge base. Inspect the provider diff instead.")
    start = bases[0]
    snapshot = start + ".." + head
    raw = git("diff", "--name-only", "--no-renames", "--ignore-submodules=none",
              "-z", start, head, "--")
    files = set(map(os.fsdecode, raw.split(b"\0")[:-1]))
    folder = Path(os.fsdecode(git("rev-parse", "--git-common-dir").rstrip(b"\n"))) / "walk-me-through"
    state = folder / (hashlib.sha256(args.session.encode()).hexdigest()+".json")
    old = json.loads(state.read_text()) if state.exists() else {}
    same = old.get("snapshot") == snapshot
    done = files.intersection(old.get("confirmed", [])) if same else set()
    if args.confirm:
        if args.snapshot != snapshot:
            parser.error("Snapshot missing or changed. Refresh and review before confirming.")
        unknown = set(args.confirm) - files
        if unknown:
            parser.error("Paths outside comparison: " + repr(unknown))
        done.update(args.confirm)
        folder.mkdir(exist_ok=True, mode=0o700)
        with tempfile.NamedTemporaryFile(mode="w", dir=folder, delete=False) as tmp:
            json.dump(dict(snapshot=snapshot, confirmed=sorted(done)), tmp)
        os.replace(tmp.name, state)
    print(json.dumps(dict(snapshot=snapshot, previous_snapshot=None if same else old.get("snapshot"),
                          total=len(files), confirmed=sorted(done), pending=sorted(files-done)),
                     indent=2))

if __name__ == "__main__":
    main()
