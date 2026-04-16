import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="LinkedIn → Email Finder", layout="centered")

st.title("📧 LinkedIn URL → Email Finder")

API_KEY = st.secrets["CONTACTOUT_API_KEY"]

# -------- FUNCTION --------
def get_email(linkedin_url):
    url = "https://api.contactout.com/v1/linkedin/enrich"

    headers = {
        "token": API_KEY,
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    params = {
        "profile": linkedin_url
    }

    try:
        res = requests.get(url, headers=headers, params=params)
        data = res.json()

        profile = data.get("profile", {})

        # 🔥 ONLY EMAILS
        emails = profile.get("email", [])
        work_emails = profile.get("work_email", [])
        personal_emails = profile.get("personal_email", [])

        all_emails = list(set(emails + work_emails + personal_emails))

        return all_emails

    except:
        return []

# -------- INPUT --------
linkedin_url = st.text_input("Enter LinkedIn Profile URL")

# -------- BUTTON --------
if st.button("Find Email", type="primary"):

    if not linkedin_url:
        st.warning("Please enter LinkedIn URL")

    else:
        with st.spinner("Fetching emails..."):

            emails = get_email(linkedin_url)

            if emails:
                st.success("Emails Found 🎉")

                for email in emails[:10]:   # max 10 emails
                    st.code(email, language=None)

                st.info("Click the email box to copy")

            else:
                st.error("No emails found")
