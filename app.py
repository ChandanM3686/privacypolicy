import streamlit as st

# Page config
st.set_page_config(
    page_title="Privacy Policy",
    page_icon="🔒",
    layout="centered"
)

st.title("🔒 Privacy Policy")

st.markdown("""
We value your privacy and are committed to protecting your information.

---

### 📌 Information We Collect
We collect basic information such as your **email address** when you create an account or sign in.

---

### 💾 Data Storage
Your data is securely stored using **Google Firebase services**.

---

### 🔐 Data Usage
- We **do not sell** your data.
- Your data is used **only to provide and improve the app**.

---

### ❌ Data Deletion
You can request deletion of your data at any time.

📧 **Email:** Litms.info@gmail.com  

Once requested, we will delete your account and all associated data.

---

### ⚠️ Disclaimer
This app is for **educational purposes only** and does **not provide professional medical advice**.

In case of a medical emergency, always consult a **qualified healthcare provider**.

---

_Last updated: September 2026_
""")

st.divider()

st.caption("© 2026 My first Aid app. All rights reserved.")
