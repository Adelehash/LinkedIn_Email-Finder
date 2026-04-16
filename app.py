import streamlit as st
import requests

st.set_page_config(page_title="LinkedIn → Email Finder", layout="centered")

st.title("📧 LinkedIn URL → Email Finder")

API_KEY = st.secrets["CONTACTOUT_API_KEY"]

# -------- FUNCTION --------
def get_contact(linkedin_url):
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

        # ✅ Extract name
        full_name = profile.get("full_name", "")
        first_name = full_name.split(" ")[0] if full_name else ""

        # ✅ Extract emails
        emails = profile.get("email", [])
        work_emails = profile.get("work_email", [])
        personal_emails = profile.get("personal_email", [])

        # Combine all emails (remove duplicates)
        all_emails = list(set(emails + work_emails + personal_emails))

        return first_name, all_emails

    except:
        return "", []

# -------- INPUT --------
linkedin_url = st.text_input("Enter LinkedIn Profile URL")

# -------- BUTTON --------
if st.button("Find Email", type="primary"):

    if not linkedin_url:
        st.warning("Please enter LinkedIn URL")

    else:
        with st.spinner("Fetching emails..."):

            first_name, emails = get_contact(linkedin_url)

            if emails:
                st.success("Emails Found 🎉")

                # Show name
                if first_name:
                    st.markdown(f"### 👤 {first_name}")

                # Show emails
                for email in emails:
                    st.code(email, language=None)

                st.info("Click the email box to copy")

            else:
                st.error("No emails found")
