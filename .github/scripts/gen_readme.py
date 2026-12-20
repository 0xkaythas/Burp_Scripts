import os
import re

HEADER = """# Burp_Scripts

Custom scripts, workflows, and automation extensions for **Burp Suite** and **Caido**, built while solving labs on **PortSwigger Web Security Academy** and preparing for the **BSCP (Burp Suite Certified Practitioner)** exam.

## 📂 Available Scripts & Workflows

| Category | Script | Lab / Description |
| :--- | :--- | :--- |
"""

FOOTER = """
## 🚀 Usage

### Caido Active Workflows (`/caido`)
1. Open **Caido** → **Workflows** → **New workflow** → **Active**.
2. Connect nodes: `[Active Start]` → `[JavaScript]` → `[Active End]`.
3. Paste the `.js` code into the `[JavaScript]` node and save.
4. Right-click any captured request to the target host → **Run workflow** → select your workflow.

## ⚠️ Disclaimer
All scripts and workflows in this repository are created strictly for educational purposes and authorized security testing.
"""

def extract_description(filepath):
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            head = f.read(1000)

        for key in ["Lab:", "Description:", "Target:"]:
            match = re.search(rf"{key}\s*(.+)", head)

            if match:
                desc = match.group(1).strip()
                desc = desc.split("-->", 1)[0].strip()
                return desc.rstrip("*/").strip()

    except Exception:
        pass

    return "Custom security script / workflow"

rows = []
ignore_dirs = {".git", ".github"}

for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in sorted(dirs) if d not in ignore_dirs]
    for file in sorted(files):
        if root == "." or file.startswith("."):
            continue
        rel_path = os.path.join(root, file).replace("\\", "/").lstrip("./")
        category = rel_path.split("/")[0].capitalize()
        desc = extract_description(rel_path)
        rows.append(f"| **{category}** | [`{file}`](./{rel_path}) | {desc} |")

with open("README.md", "w", encoding="utf-8") as f:
    f.write(HEADER + "\n".join(rows) + "\n" + FOOTER)
