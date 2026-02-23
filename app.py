import streamlit as st
from urllib.parse import urlparse

st.set_page_config(page_title="Authorized URL Checker", page_icon="🔐")
st.title("🔐 Authorized URL Detection System")

st.write("Only **AUTHORIZED websites** are SAFE. All others are treated as **PHISHING**.")

# ✅ Authorized (whitelist) domains
AUTHORIZED_DOMAINS = [
    "google.com",
    "amazon.in",
    "amazon.com",
    "microsoft.com",
    "infosys.com",
    "flipkart.com"
    "facebook.com",
    "twitter.com",
    "linkedin.com",
    "github.com",
    "instagram.com",
]

def extract_domain(url):
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        if domain.startswith("www."):
            domain = domain.replace("www.", "")
        return domain
    except:
        return ""

url = st.text_input("👉 Enter URL")

if st.button("Check URL"):
    if not url:
        st.warning("Please enter a URL")
    else:
        domain = extract_domain(url)

        if domain in AUTHORIZED_DOMAINS:
            st.success("✅ SAFE URL")
            risk = 0
            st.write("### Risk Analysis")
            st.write(f"Phishing % : {risk}%")
            st.write(f"Safe % : {100-risk}%")
            st.write("### Explanation")
            st.write("- Domain is present in authorized whitelist")
        else:
            st.error("🚨 PHISHING URL")
            risk = 10  # small internal risk
            st.write("### Risk Analysis")
            st.write(f"Phishing % : {risk}%")
            st.write(f"Safe % : {100-risk}%")
            st.write("### Explanation")
            st.write(f"- `{domain}` is NOT in authorized domain list")