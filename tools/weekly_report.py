"""Summarize catalog link changes and test evidence for the weekly Actions report."""

import json
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULES = Path("data/modules")
TESTS = Path("data/tests")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def previous_link(commit, path, previous_paths):
    if path.as_posix() not in previous_paths:
        return None
    return json.loads(git("show", f"{commit}:{path.as_posix()}")).get("product_url")


def main():
    baseline = git("rev-list", "--first-parent", "--max-count=1", "--before=7 days ago", "HEAD").strip()
    links = {
        path.relative_to(ROOT): read_json(path).get("product_url")
        for path in sorted((ROOT / MODULES).glob("*.json"))
    }

    print("## Catalog links\n")
    print(f"- Modules with a product link: {sum(bool(url) for url in links.values())}/{len(links)}")
    if baseline:
        previous_paths = set(git("ls-tree", "-r", "--name-only", baseline, "--", str(MODULES)).splitlines())
        print("\nProduct links added or updated in the last seven days:\n")
        changed_links = [
            path for path, url in links.items()
            if url and url != previous_link(baseline, path, previous_paths)
        ]
        for path in changed_links:
            print(f"- `{path.stem}`")
        if not changed_links:
            print("No changes.")
    else:
        print("\nAn older commit is needed to compare product links over seven days.")

    tests = Counter(read_json(path).get("source") for path in (ROOT / TESTS).rglob("*.json"))
    print("\n## Recorded test evidence\n")
    print(f"- Laboratory tests: {tests['lab-test']}")
    print(f"- Field reports: {tests['field-report']}")
    print(f"- Other test records: {sum(tests.values()) - tests['lab-test'] - tests['field-report']}")


if __name__ == "__main__":
    main()
