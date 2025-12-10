# 💳 UPI QR Code Generator (Python — CLI)

A simple and efficient **UPI QR code generator** written in **Python**.  
Generates a QR code for any UPI ID and payee name, saving the image locally for easy sharing or printing.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Runtime-CLI-blue" alt="Runtime">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-qrcode-orange" alt="qrcode Dependency">
</p>

---

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Quick Start](#-quick-start)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Customization](#-customization)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)

---

## ✨ Features

- ✅ **Generates UPI QR codes** for any UPI ID and payee name
- 💾 **Saves QR code image** locally with a custom filename
- 🧑‍💻 **Simple CLI interface** — just run and enter details
- 🛡️ **No impact on existing data** — generates new QR codes only
- 🐍 **Minimal dependencies** — only requires `qrcode` library

---

## 🎬 Demo

```text
Enter UPI ID (e.g., yourname@upi): johndoe@upi
Enter Payee Name: John Doe
✅ QR code saved at: /home/user/john_doe_upi_qr.png
```
---

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install qrcode[pil]
   ```

2. **Run the script:**
   ```bash
    python upi_qr_generator.py
   ```

3. **Enter UPI ID and payee name when prompted.**
4. **Find your QR code image in the current directory.**

---

## 🛠️ How It Works
- Prompts for UPI ID and payee name via CLI.
- Constructs a UPI payment URL.
- Generates a QR code from the URL.
- Saves the QR image locally with a filename based on the payee name.

## 📁 Project Structure
```py
upi_qr_generator.py
README.md
```
---

## 🖌️ Customization
**- Change output filename:**
The script automatically creates a filename based on the payee name. You can modify this logic in the script.

**- Change QR code colors:**
Update fill_color and back_color in the code to customize QR appearance.

---
## 🆘 Troubleshooting
**- qrcode not found?**
Run pip install qrcode[pil] to install the required package.

**- Permission issues saving image?**
Make sure you have write access to the directory.

---
## 📝 License
MIT License
---