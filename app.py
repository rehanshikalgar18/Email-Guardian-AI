import streamlit as st
from utils.predictor import predict_email

st.set_page_config(
    page_title="Email Guardian AI",
    page_icon="🛡️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    padding-top: 2rem;
}

.stButton > button {
    width: 100%;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Email Guardian AI")
st.subheader("AI Powered Spam & Phishing Detection")

email_text = st.text_area(
    "Paste Email/SMS Content",
    height=250
)

if st.button("Analyze Email"):

    if email_text.strip() == "":
        st.warning("Please enter some email content.")
    else:

        prediction, confidence = predict_email(email_text)

        risk_score = round(confidence * 100, 2)

        if prediction == 1:

            st.error("⚠️ Suspicious Email Detected")

            st.metric(
                "Risk Score",
                f"{risk_score}%"
            )

            st.warning("""
Possible reasons:
- Prize Scam
- Urgent Action Request
- Suspicious Links
- Financial Fraud
- Unknown Sender
            """)

        else:

            st.success("✅ Email Appears Safe")

            st.metric(
                "Confidence",
                f"{risk_score}%"
            )

            st.info("""
No major spam indicators detected.
            """)