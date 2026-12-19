import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+")
CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069]")
CATEGORIES = frozenset({"tools", "personalization"})


def check(condition, message):
    if not condition:
        raise ValueError(message)


def field(entry, key, limit):
    value = entry.get(key)
    check(
        isinstance(value, str)
        and value.strip()
        and len(value.encode("utf-16-le")) // 2 <= limit
        and not CONTROL.search(value),
        f"Invalid {key}",
    )
    return value.strip()


def validate(root):
    content = (root / "apps.json").read_bytes()
    check(len(content) <= 256 * 1024, "apps.json exceeds 256 KiB")
    feed = json.loads(content.decode("utf-8"))
    check(type(feed.get("schemaVersion")) is int and feed["schemaVersion"] == 1, "Expected schemaVersion 1")
    apps = feed.get("apps")
    check(isinstance(apps, list) and len(apps) <= 200, "Expected at most 200 apps")
    seen = set()
    pages = []
    for app in apps:
        package = field(app, "packageName", 255)
        check(PACKAGE.fullmatch(package) and package not in seen, f"Invalid or duplicate package: {package}")
        seen.add(package)
        field(app, "name", 80)
        field(app, "summary", 260)
        pages.append(field(app, "url", 1024))
        category = field(app, "category", 80)
        check(category in CATEGORIES, f"Unknown category: {category}")
        evidence = root / "verification" / f"{package}.md"
        check(evidence.is_file() and evidence.read_text(encoding="utf-8").strip(), f"Missing verification: {package}")
    check_pages(pages)


def check_pages(pages):
    if not pages:
        return
    result = subprocess.run(
        ["java", str(ROOT / "scripts" / "CheckPages.java")],
        input="\n".join(pages) + "\n",
        capture_output=True,
        encoding="utf-8",
        timeout=30,
    )
    check(result.returncode == 0, result.stderr.strip() or "Invalid official HTTPS page")


if __name__ == "__main__":
    try:
        validate(ROOT)
    except (AttributeError, OSError, TypeError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
