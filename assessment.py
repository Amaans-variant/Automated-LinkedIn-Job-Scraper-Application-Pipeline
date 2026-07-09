import os
import re
import smtplib
import urllib.parse
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from playwright.sync_api import sync_playwright

# ==========================================
# 1. GLOBAL SYSTEM CONFIGURATION
# ==========================================
GMAIL_USER = "your_email@gmail.com"                # The sender email
GMAIL_APP_PASSWORD = "YOUR_16_CHARACTER_APP_PASSWORD"        # Your 16-character Google App Password
RESUME_PATH = "resume.pdf"

LINKEDIN_EMAIL = "your_linkedin_email@domain.com"  # Put your LinkedIn login email here
LINKEDIN_PASSWORD = "your_linkedin_password"      # Put your LinkedIn login password here   
KEYWORDS = '"JAVA DEVELOPER" "CONTRACT"'          # You can change this to your required feild of interest

# ... (rest of your code stays exactly the same) ...

# ==========================================
# 2. EMAIL TRANSMISSION ENGINE
# ==========================================
def send_email_via_gmail(to_email):
    print(f"📧 Initializing backend SMTP server delivery to: {to_email}")
    msg = MIMEMultipart()
    msg['From'] = GMAIL_USER
    msg['To'] = to_email
    msg['Subject'] = "Application for Contract Java Developer Position"
    
    body = "Dear Hiring Team,\n\nI am writing to express my interest in the Contract Java Developer opening posted on LinkedIn. Please find my candidate qualification file attached for your tracking review.\n\nBest regards,\nCandidate Name"
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        with open(RESUME_PATH, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename={RESUME_PATH}")
            msg.attach(part)
            
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_USER, to_email, msg.as_string())
        server.quit()
        print(f"✅ Success! Validation packet safely delivered to {to_email}")
    except FileNotFoundError:
        print(f"❌ Error: '{RESUME_PATH}' not found! Please place it in the same directory.")
    except Exception as e:
        print(f"❌ SMTP Connection Interrupted: {e}")

# ==========================================
# 3. WEB AUTOMATION MECHANICS
# ==========================================
def run_assessment():
    extracted_emails = set()
    regex_email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) 
        context = browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        print("🔐 Initiating automated LinkedIn login sequence...")
        page.goto("https://www.linkedin.com/login", wait_until="load")
        page.wait_for_timeout(3000) 
        
        print("⚙️ Locating strictly visible input fields to bypass honeypots...")
        email_field = page.locator("input#username:visible, input#session_key:visible, input[type='text']:visible, input[type='email']:visible").first
        password_field = page.locator("input#password:visible, input#session_password:visible, input[type='password']:visible").first
        
        email_field.fill(LINKEDIN_EMAIL)
        password_field.fill(LINKEDIN_PASSWORD)
        
        print("⚙️ Submitting credentials via keyboard Enter...")
        password_field.press("Enter")
        
        print("⏳ Security Pause: Allowing dashboard feed to settle...")
        page.wait_for_timeout(7000) 
        
        # 🚨 FIX 1: URL Injection - We bake the "Past 24h" filter directly into the routing string!
        encoded_query = urllib.parse.quote(KEYWORDS)
        # Adding &datePosted=%22past-24h%22 directly bypasses the need to click the UI filters
        search_url = f"https://www.linkedin.com/search/results/content/?keywords={encoded_query}&datePosted=%22past-24h%22&origin=SWITCH_SEARCH_VERTICAL"
        
        print(f"🔍 Directing browser straight to query feed target layout (with 24h filter applied)...")
        page.goto(search_url, wait_until="load")
        
        print("⏳ Waiting for feed to populate...")
        page.wait_for_timeout(5000)
        
        # 🚨 FIX 2: Force scrolling to trigger lazy-loaded posts
        print("📜 Scrolling down to force lazy-loaded posts into the DOM...")
        page.mouse.wheel(0, 2000)
        page.wait_for_timeout(3000)
        page.mouse.wheel(0, 2000)
        page.wait_for_timeout(3000)

        print("📄 Commencing full-page body text scan (bypassing HTML classes)...")
        # Grab ALL visible text on the entire page
        full_page_text = page.locator("body").inner_text()
        
        found_emails = re.findall(regex_email_pattern, full_page_text)
        for email in found_emails:
            clean_email = email.lower()
            # Filter out useless system emails or fake artifacts
            if "reply" not in clean_email and "linkedin" not in clean_email and clean_email not in extracted_emails:
                extracted_emails.add(clean_email)
                print(f"🎯 Pattern Signature Discovered: {clean_email}")

        browser.close()

    # ==========================================
    # 4. SAFETY LOOPBACK TRIGGER
    # ==========================================
    if extracted_emails:
        print(f"\n✅ Extraction Complete. Found {len(extracted_emails)} unique leads.")
        print("🛡️ Triggering Safety Override: Routing one loopback email to sender inbox.")
        send_email_via_gmail(GMAIL_USER) 
    else:
        print("\n⚠️ No emails extracted from the feed. Aborting SMTP delivery.")

if __name__ == "__main__":
    run_assessment()