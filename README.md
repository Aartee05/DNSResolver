# 🌐 DNS Resolver

A simple desktop GUI application that allows users to resolve domain names into IP addresses using Python’s built-in `socket` library and a clean Tkinter interface.

---

## 📌 Features

✅ Enter any domain name and get its IP address  
✅ Instant DNS resolution using `socket.gethostbyname()`  
✅ Error handling for invalid domains  
✅ Clean and responsive UI using `ttk`  
✅ Lightweight, runs on any system with Python installed

---

## 🖥️ Demo

!https://github.com/Aartee05/DNSResolver/blob/main/dnsoutput.docx  
*A screenshot of the DNS Resolver Tool GUI*

---

## ⚙️ Requirements

- Python 3.x
- Tkinter (usually comes pre-installed)
- No external dependencies required

---

## 🚀 Getting Started

### 🔻 Clone the Repository

```bash
git clone https://github.com/your-username/dns-resolver-tool.git
cd dns-resolver-tool

## 🧠 How It Works
User inputs a domain (e.g., example.com)

On clicking "Get IP Address", the script uses:

python
Copy
Edit
socket.gethostbyname(domain)
The resolved IP is displayed in a read-only field

If domain is invalid, it shows an error ❌


