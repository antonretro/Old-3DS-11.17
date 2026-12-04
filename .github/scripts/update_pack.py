"""Check the bundled 3DS tools for new releases and build a draft release.

Runs from the GitHub Action in .github/workflows/update-pack.yml.
It never publishes anything: it only makes a DRAFT release for you to check.

How it works:
1. Reads .github/pack-versions.json (the versions currently in the pack).
2. Asks GitHub for the latest release of each tool.
3. If nothing changed, it stops.
4. Otherwise it downloads the pack zip from your latest published release,
   replaces only the files that are already in the zip with the new official
   files, and uploads the result as a draft release.
5. Saves the new versions to pack-versions.json.
"""

import fnmatch
import io
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from datetime import date

VERSIONS_FILE = ".github/pack-versions.json"
REPO = os.environ["GITHUB_REPOSITORY"]

# Each tool: where it comes from, which release file to get, and which files
# inside it go where in the pack. A file is only replaced if the pack already
# has it, so one list works for the New, Old and Finalizing packs.
TOOLS = {
    "Luma3DS": {
        "repo": "LumaTeam/Luma3DS",
        "asset": "Luma3DS*.zip",
        "files": {
            "boot.firm": "boot.firm",
            "boot.3dsx": "boot.3dsx",
            "config/ssl/cacert.pem": "config/ssl/cacert.pem",
        },
    },
    "GodMode9": {
        "repo": "d0k3/GodMode9",
        "asset": "GodMode9-*.zip",
        "files": {
            "GodMode9.firm": "luma/payloads/GodMode9.firm",
            "gm9/scripts/GM9Megascript.gm9": "finalize/GM9Megascript.gm9",
        },
    },
    "Checkpoint": {"repo": "FlagBrew/Checkpoint", "asset": "Checkpoint.cia",
                   "files": {"": "finalize/Checkpoint.cia"}},
    "Universal-Updater": {"repo": "Universal-Team/Universal-Updater", "asset": "Universal-Updater.cia",
                          "files": {"": "finalize/Universal-Updater.cia"}},
    "ftpd": {"repo": "mtheall/ftpd", "asset": "ftpd.cia",
             "files": {"": "finalize/ftpd.cia"}},
    "Anemone3DS": {"repo": "astronautlevel2/Anemone3DS", "asset": "Anemone3DS.cia",
                   "files": {"": "finalize/Anemone3DS.cia"}},
    "FBI (cia)": {"repo": "Steveice10/FBI", "asset": "FBI.cia",
                  "files": {"": "finalize/FBI.cia"}},
    "FBI (3dsx)": {"repo": "Steveice10/FBI", "asset": "FBI.3dsx",
                   "files": {"": "3ds/FBI.3dsx"}},
}


def gh_json(*args):
    out = subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def download(asset):
    """Download a release file through the GitHub API (uses the same login as gh)."""
    return subprocess.run(
        ["gh", "api", "-H", "Accept: application/octet-stream", asset["url"]],
        check=True, capture_output=True).stdout


def latest_release(repo):
    return gh_json(f"repos/{repo}/releases/latest")


def main():
    with open(VERSIONS_FILE, encoding="utf-8") as f:
        current = json.load(f)

    changes = {}
    new_files = {}  # path inside the pack (after the top folder) -> bytes
    for name, tool in TOOLS.items():
        rel = latest_release(tool["repo"])
        tag = rel["tag_name"]
        if current.get(name) == tag:
            continue
        asset = next((a for a in rel["assets"] if fnmatch.fnmatch(a["name"], tool["asset"])), None)
        if asset is None:
            print(f"!! {name} {tag}: no file matching {tool['asset']}, skipping")
            continue
        data = download(asset)
        if asset["name"].endswith(".zip") and "" not in tool["files"]:
            z = zipfile.ZipFile(io.BytesIO(data))
            names = z.namelist()
            for src, dst in tool["files"].items():
                match = src if src in names else next((n for n in names if n.endswith("/" + src)), None)
                if match is None:
                    print(f"!! {name} {tag}: {src} not in {asset['name']}")
                    continue
                new_files[dst] = z.read(match)
        else:
            new_files[tool["files"][""]] = data
        changes[name] = (current.get(name, "?"), tag)

    if not changes:
        print("Everything is up to date.")
        return

    # Get the current pack zip from the latest published release.
    mine = latest_release(REPO)
    pack = next(a for a in mine["assets"] if a["name"].endswith(".zip"))
    old_zip = zipfile.ZipFile(io.BytesIO(download(pack)))

    replaced = []
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as new_zip:
        for info in old_zip.infolist():
            path = info.filename
            inner = path.split("/", 1)[1] if "/" in path else path
            # Full packs have a top folder; the finalize pack starts at finalize/.
            key = inner if inner in new_files else (path if path in new_files else None)
            if key and not info.is_dir():
                new_zip.writestr(info, new_files[key])
                replaced.append(path)
            else:
                new_zip.writestr(info, old_zip.read(info))

    if not replaced:
        print("New versions found, but none of their files are in this pack. Nothing to do.")
        current.update({k: v[1] for k, v in changes.items()})
        save(current)
        return

    tmp = os.path.join(tempfile.mkdtemp(), pack["name"])
    with open(tmp, "wb") as f:
        f.write(out.getvalue())

    today = date.today().isoformat()
    lines = [f"**Automatic update check, {today}**", "",
             "New official releases found:", ""]
    lines += [f"- {k}: {old} -> **{new}**" for k, (old, new) in changes.items()]
    lines += ["", "Files replaced in the pack:", ""]
    lines += [f"- `{p}`" for p in replaced]
    lines += ["", "This is a **draft**. Test it, then edit the notes and press Publish.",
              "All bundled tools are the official releases from their original authors."]
    notes = os.path.join(os.path.dirname(tmp), "notes.md")
    with open(notes, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    tag = "v" + today.replace("-", ".")
    if os.environ.get("DRY_RUN"):
        print("DRY RUN: would create draft", tag, "with", tmp)
        print("\n".join(lines))
        return
    subprocess.run(["gh", "release", "create", tag, tmp, "--repo", REPO, "--draft",
                    "--title", f"Update {today} (draft, needs testing)", "--notes-file", notes],
                   check=True)

    current.update({k: v[1] for k, v in changes.items()})
    save(current)
    print("Draft release created:", tag)


def save(data):
    with open(VERSIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    sys.exit(main())
