# Burp_Scripts

Custom scripts, workflows, and automation extensions for **Burp Suite** and **Caido**, built while solving labs on **PortSwigger Web Security Academy** and preparing for the **BSCP (Burp Suite Certified Practitioner)** exam.

## 📂 Available Scripts & Workflows

| Category | Script | Lab / Description |
| :--- | :--- | :--- |
| **Caido** | [`PortSwigger_Lab_2FA_bypass_using_a_brute-force_attack.js`](./caido/PortSwigger_Lab_2FA_bypass_using_a_brute-force_attack.js) | PortSwigger Web Security Academy - 2FA bypass using a brute-force attack |

## 🚀 Usage

### Caido Active Workflows (`/caido`)
1. Open **Caido** → **Workflows** → **New workflow** → **Active**.
2. Connect nodes: `[Active Start]` → `[JavaScript]` → `[Active End]`.
3. Paste the `.js` code into the `[JavaScript]` node and save.
4. Right-click any captured request to the target host → **Run workflow** → select your workflow.

## ⚠️ Disclaimer
All scripts and workflows in this repository are created strictly for educational purposes and authorized security testing.
