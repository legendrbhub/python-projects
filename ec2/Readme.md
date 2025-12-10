# ☁️ AWS EC2 Instance Creator (Python — CLI)

A practical Python script to automate the creation of an AWS EC2 instance (including key pair and security group) using the **boto3** library.  
Easily set up a new EC2 instance in your AWS account with custom parameters, right from the command line!

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/AWS-EC2-orange?logo=amazon-aws&logoColor=white" alt="AWS EC2">
  <img src="https://img.shields.io/badge/Runtime-CLI-blue" alt="Runtime">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-boto3-blue" alt="boto3 Dependency">
</p>

---

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Quick Start](#-quick-start)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Customization](#-customization)
- [License](#-license)

---

## ✨ Features

- ✅ **Create an EC2 instance** in your AWS account via CLI
- 🔑 Automatically creates a new Key Pair (or skips if it exists)
- 🛡️ Creates a Security Group with SSH (port 22) open
- 🧑‍💻 User-friendly prompts for all main parameters (AMI, VPC, instance type, etc.)
- 🐍 Written in pure Python using `boto3`
- 📄 Key Pair is saved as a `.pem` file with secure permissions

---

## 🎬 Demo

```text
Enter Key Pair Name: my-keypair
Enter Security Group Name: my-secgroup
Enter VPC ID (default: vpc-xxxxxxxx): 
Enter Instance Type (default: t2.micro): 
Enter AMI ID (default: ami-xxxxxxxx): 
Key Pair my-keypair created and saved to my-keypair.pem
Security Group ID: sg-xxxxxxxx
Ingress rule for SSH added to security group 'sgr-xxxxxxxx':
Waiting for EC2 instance i-xxxxxxxxxxxxxxxxx to be in 'running' state...
EC2 Instance Created i-xxxxxxxxxxxxxxxxx
EC2 Instance State running
EC2 Instance Private IP 172.31.0.123
EC2 Instance Public IP 3.92.12.34
```
---

## 🚀 Quick Start

1. **Clone or download this repository.**
2. **Install dependencies:**
   ```bash
   pip install boto3
   ```
3. **Configure your AWS credentials** (with aws configure or environment variables).
4. **Run the script:**
   ```bash
   python create_ec2.py
   ```
5. **Follow the prompts to enter your details and create your EC2 instance!**

---

## 🛠️ How It Works
- Prompts the user for Key Pair name, Security Group name, VPC ID, Instance Type, and AMI ID (with defaults).
- Creates a Key Pair and saves it as a PEM file (if not already present).
- Creates a Security Group with SSH access (port 22) and tags it.
- Launches an EC2 instance using the specified parameters.
- Waits for the instance to be running, then displays instance details (ID, state, private and public IP).

## 📁 Project Structure

```bash
create_ec2.py
README.md
```
---

## 🖌️ Customization
**- Default Parameters:**
Change the default VPC, subnet, instance type, or AMI in the script.

**- Security Group Rules:**
Add or modify ingress/egress rules as needed.

**- Tagging:**
Update or add more tags for better resource management.

---

## 📝 License
MIT License

---

**Happy cloud computing! ☁️🚀**
