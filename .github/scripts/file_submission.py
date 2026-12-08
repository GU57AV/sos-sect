"""Turn an approved "Submit FOIA records" issue into an archive folder.

Reads the issue from environment variables (never from the command line, so
untrusted text is not interpreted by a shell), downloads the attached files,
writes request.md and SHA256SUMS, and updates the town or agency README.

Environment:
  ISSUE_NUMBER, ISSUE_BODY, ISSUE_URL, ISSUE_AUTHOR
  GITHUB_OUTPUT (set by Actions): receives folder=, subject=, files= lines
"""

import datetime
import hashlib
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

TOWNS = {
    "Bozrah": "bozrah",
    "Colchester": "colchester",
    "East Lyme": "east-lyme",
    "Franklin": "franklin",
    "Griswold": "griswold",
    "Groton (City)": "groton-city",
    "Groton (Town)": "groton-town",
    "Jewett City (Borough)": "jewett-city-borough",
    "Lebanon": "lebanon",
    "Ledyard": "ledyard",
    "Lisbon": "lisbon",
    "Montville": "montville",
    "New London": "new-london",
    "North Stonington": "north-stonington",
    "Norwich": "norwich",
    "Preston": "preston",
    "Salem": "salem",
    "Sprague": "sprague",
    "Stonington (Town)": "stonington-town",
    "Stonington (Borough)": "stonington-borough",
    "Waterford": "waterford",
    "Windham": "windham",
}

LABELS = {
    "Town or agency type": "town",
    "Agency or department": "agency",
    "What the records are about": "subject",
    "Date you sent the request": "date_requested",
    "Date you got the records": "date_answered",
    "Tracking or reference number": "tracking",
    "Your request": "request_text",
    "What they sent back": "response_summary",
    "Documents": "files",
}

ALLOWED_EXT = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".tif", ".tiff",
    ".xlsx", ".xls", ".csv", ".docx", ".doc", ".txt", ".eml", ".msg", ".pptx",
}
MAX_BYTES = 95 * 1024 * 1024  # stay under GitHub's 100 MB file limit
ATTACHMENT = re.compile(
    r"(!?)\[([^\]]*)\]\((https://github\.com/user-attachments/(?:files|assets)/[^\s)]+)\)"
    r"|(https://github\.com/user-attachments/(?:files|assets)/[^\s)<>\"]+)"
)


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def parse_form(body):
    """Split an issue-form body into {key: value} using the ### headings."""
    fields = {}
    parts = re.split(r"^###\s+(.+?)\s*$", body, flags=re.M)
    for i in range(1, len(parts) - 1, 2):
        key = LABELS.get(parts[i].strip())
        if key:
            value = parts[i + 1].strip()
            fields[key] = "" if value == "_No response_" else value
    return fields


def slug(text, limit=60):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:limit].rstrip("-") or "records"


def iso_date(text):
    """Return YYYY-MM-DD from common date formats, or None."""
    text = text.strip()
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", text)
    if m:
        y, mo, d = map(int, m.groups())
    else:
        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{2,4})", text)
        if not m:
            return None
        mo, d, y = map(int, m.groups())
        if y < 100:
            y += 2000
    try:
        return datetime.date(y, mo, d).isoformat()
    except ValueError:
        return None


def safe_name(name, used):
    name = urllib.parse.unquote(name).replace("\\", "/").split("/")[-1]
    name = re.sub(r"[^A-Za-z0-9._ ()&#,-]+", "_", name).strip(" .")
    if not name or name in {"SHA256SUMS", "request.md", "README.md"}:
        name = f"file_{len(used) + 1}"
    stem, ext = os.path.splitext(name)
    candidate, n = name, 2
    while candidate.lower() in used:
        candidate, n = f"{stem}_{n}{ext}", n + 1
    used.add(candidate.lower())
    return candidate


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "sos-sect-filer"})
    with urllib.request.urlopen(req, timeout=120) as r:
        final = r.geturl()
        host = urllib.parse.urlparse(final).hostname or ""
        if not (host == "github.com" or host.endswith(".githubusercontent.com")):
            fail(f"Attachment redirected to an unexpected host: {host}")
        ctype = r.headers.get("Content-Type", "")
        cdisp = r.headers.get("Content-Disposition", "")
        size = 0
        with open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                size += len(chunk)
                if size > MAX_BYTES:
                    f.close()
                    dest.unlink()
                    fail(f"{dest.name} is larger than 95 MB")
                f.write(chunk)
    return ctype, cdisp


EXT_BY_TYPE = {"image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif",
               "application/pdf": ".pdf"}


def collect_attachments(text):
    out, seen = [], set()
    for m in ATTACHMENT.finditer(text):
        is_img, label, url1, url2 = m.groups()
        url = url1 or url2
        if url in seen:
            continue
        seen.add(url)
        name = label if (label and not is_img and "." in label) else url.rstrip("/").split("/")[-1]
        out.append((url, name))
    return out


def main():
    number = os.environ["ISSUE_NUMBER"]
    body = os.environ.get("ISSUE_BODY", "")
    issue_url = os.environ.get("ISSUE_URL", "")
    f = parse_form(body)

    for required in ("town", "agency", "subject", "date_requested"):
        if not f.get(required):
            fail(f"The form field for '{required}' is empty. Edit the issue and re-apply the label.")

    town = f["town"]
    if town in TOWNS:
        base = pathlib.Path("towns") / TOWNS[town]
    elif town.startswith("State agency"):
        agency = f["agency"].strip()
        short = re.sub(r"[^A-Za-z0-9-]", "", agency)
        name = short if short and len(short) <= 12 and short.isupper() else slug(agency, 40)
        base = pathlib.Path("state") / name
    else:
        base = pathlib.Path("other") / slug(f["agency"], 40)

    date = iso_date(f["date_requested"]) or datetime.date.today().isoformat()
    folder = base / f"{date}_{slug(f['subject'], 50)}"
    n = 2
    while folder.exists():
        folder = base / f"{date}_{slug(f['subject'], 50)}-{n}"
        n += 1
    folder.mkdir(parents=True)

    attachments = collect_attachments(f.get("files", "")) or collect_attachments(body)
    if not attachments:
        fail("No uploaded files were found in the Documents box.")

    used, saved = set(), []
    for url, name in attachments:
        fname = safe_name(name, used)
        dest = folder / fname
        ctype, cdisp = download(url, dest)
        ext = os.path.splitext(fname)[1].lower()
        if not ext:
            m = re.search(r'filename="?([^";]+)', cdisp)
            guess = os.path.splitext(m.group(1))[1].lower() if m else EXT_BY_TYPE.get(ctype.split(";")[0], "")
            if guess:
                used.discard(fname.lower())
                new = safe_name(fname + guess, used)
                dest = dest.rename(folder / new)
                fname, ext = new, guess
        if ext not in ALLOWED_EXT:
            dest.unlink()
            fail(f"'{fname}' has a file type the archive doesn't accept ({ext or 'none'}).")
        saved.append(fname)

    def cell(v):
        v = (v or "").strip()
        return v.replace("|", "\\|").replace("\n", " ") if v else "—"

    def quote(v):
        v = (v or "").strip()
        return "\n".join("> " + line if line else ">" for line in v.splitlines()) if v else "_Not provided._"

    answered = f.get("date_answered", "")
    rows = "\n".join(f"| `{name}` | |" for name in saved)
    request_md = f"""# {f['subject'].strip()}

| | |
|---|---|
| Agency | {cell(f['agency'])} |
| Tracking no. | {cell(f.get('tracking'))} |
| Date requested | {cell(iso_date(f['date_requested']) or f['date_requested'])} |
| Date(s) answered | {cell(iso_date(answered) or answered)} |
| Status | Produced |
| Redactions by requester | Requester's personal information only |

Submitted through [issue #{number}]({issue_url}).

## Request

{quote(f.get('request_text'))}

## Response

{(f.get('response_summary') or '').strip() or '_Not provided._'}

## Files

| File | Description |
|---|---|
{rows}
"""
    (folder / "request.md").write_text(request_md, encoding="utf-8")

    lines = []
    for p in sorted(folder.iterdir()):
        if p.name != "SHA256SUMS":
            lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
    (folder / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")

    readme = base / "README.md"
    entry = f"- [{folder.name}]({folder.name}): {f['subject'].strip()}"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        text = text.replace("_No requests filed yet._", entry) if "_No requests filed yet._" in text else text.rstrip() + "\n" + entry + "\n"
    else:
        title = f["agency"].strip() if town.startswith("State") else f["agency"].strip()
        text = f"# {title}\n\n{entry}\n"
    readme.write_text(text, encoding="utf-8")

    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as o:
            o.write(f"folder={folder.as_posix()}\n")
            o.write(f"subject={re.sub(r'[\r\n]+', ' ', f['subject']).strip()[:80]}\n")
            o.write(f"count={len(saved)}\n")
    print(f"Filed {len(saved)} file(s) in {folder}")


if __name__ == "__main__":
    main()
