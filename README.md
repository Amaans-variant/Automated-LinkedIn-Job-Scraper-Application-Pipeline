# 🚀 Automated LinkedIn Job Scraper & Application Pipeline (API 1 Variant)

An end-to-end Python automation script designed to autonomously negotiate LinkedIn authentication, extract recruiter contact information from the feed using Regular Expressions, and trigger a backend SMTP email delivery sequence. 

This project was built to satisfy the strict requirements of the Software Engineering Internship Assessment.

---

## ⚙️ Core Architecture & Features

This script is built using Python and the `playwright` browser automation library. It utilizes several advanced techniques to ensure reliable execution:

* **Honeypot Bypass:** Implements strict `:visible` DOM locators and keyboard `Enter` event triggers to completely bypass LinkedIn's hidden, anti-bot form fields.
* **URL Filter Injection:** Bypasses dynamic UI buttons by injecting the `&datePosted="past-24h"` query parameter directly into the routing URL.
* **DOM Text Scraping:** Forces continuous mouse scrolling to trigger lazy-loaded posts, then scans the raw, unformatted `<body>` text to prevent script failure due to randomized HTML classes.
* **Regex Data Extraction:** Identifies and filters valid recruiter email addresses while dropping generic system identifiers (e.g., `reply@linkedin.com`).
* **Safe Loopback SMTP:** Connects to a secure Google SMTP backend using a 16-character App Password to serialize and attach a PDF document. To prevent mass-spamming during evaluation, it triggers a single "Proof of Work" loopback email to the sender's own inbox.

---

## 🛠️ Prerequisites

Before running this pipeline, ensure your system has the following installed:
* Python 3.x
* A valid LinkedIn Account
* A Gmail Account with a generated **16-Character App Password** (See instructions below).
* A PDF file named `resume.pdf` placed in the root directory.

---

## 🔑 How to Generate a Google App Password

Standard Google passwords will block automated SMTP connections. You must generate a dedicated App Password.

#### 💡 How to get your 16-character App Password instantly:
1. Ensure **2-Step Verification** is turned **ON** in your Google account settings.
2. Click directly on this link to bypass the menus: **[myaccount.google.com/apppasswords](https://google.com)**
3. Confirm your main password, type `AssessmentBot` into the text box, and click **Create**.
4. Copy the generated 16-character key and paste it directly into your script.


---

## 📦 Installation & Setup

Choose the setup instructions based on your operating system. 

### For Linux / macOS
**1. Initialize the Virtual Environment**
Create an isolated Python sandbox to prevent dependency conflicts:
    python3 -m venv venv
    source venv/bin/activate

**2. Install Dependencies**
Install the Playwright engine and its required Chromium browser binaries:
    pip install playwright
    playwright install chromium

### For Windows
**1. Initialize the Virtual Environment**
Open Command Prompt or PowerShell in your project folder and run:
    python -m venv venv
    venv\Scripts\activate

**2. Install Dependencies**
Install the Playwright engine and its required Chromium browser binaries:
    pip install playwright
    playwright install chromium

---

## 🔐 Configuration

Open `assessment.py` and locate the **Global System Configuration** block at the top of the file. Update the following variables with your secure credentials:

    GMAIL_USER = "your_email@gmail.com" 
    GMAIL_APP_PASSWORD = "YOUR_16_CHAR_APP_PASSWORD" 

    LINKEDIN_EMAIL = "your_linkedin_email@domain.com" 
    LINKEDIN_PASSWORD = "your_linkedin_password"      

*Note: Never commit your actual passwords to a public version control repository.*

---

## 🚀 Execution

Ensure your virtual environment is active and your `resume.pdf` file is in the same directory as the script. Run the automation sequence:

### On Linux / macOS
    python3 assessment.py

### On Windows
    python assessment.py

**Execution Flow:**
1. A Chromium window will launch and execute the login sequence.
2. The browser will navigate to the search query and scroll the feed to gather data.
3. The terminal will log all successfully extracted Regex signatures.
4. The browser will close, and the backend SMTP server will fire a single loopback email to the `GMAIL_USER` address containing the attached PDF.