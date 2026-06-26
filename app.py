import streamlit as st
import re
from urllib.parse import urlparse

from utils.predictor import predict_email
from utils.report_generator import generate_report
from utils.url_checker import check_url
from utils.history import save_history, load_history


# ---------------- Page Configuration ----------------

st.set_page_config(
    page_title="Email Guardian AI",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.main{
    padding-top:20px;
}

.stButton>button{
    width:100%;
    height:55px;
    font-size:18px;
    font-weight:bold;
    border-radius:10px;
}

div[data-testid="metric-container"]{
    border-radius:12px;
    padding:15px;
    border:1px solid #dddddd;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Title ----------------

st.title("🛡️ Email Guardian AI")

st.caption(
    "Machine Learning Powered Spam & Phishing Detection System"
)

st.divider()


# ---------------- URL Analyzer ----------------

def analyze_urls(urls):

    risks = []

    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "goo.gl",
        "t.co",
        "is.gd",
        "ow.ly"
    ]

    for url in urls:

        parsed = urlparse(url)

        domain = parsed.netloc.lower()

        # Shortened URL

        if any(x in domain for x in shorteners):

            risks.append(
                f"Shortened URL detected ({domain})"
            )

        # IP Address

        if re.match(r"^\d+\.\d+\.\d+\.\d+$", domain):

            risks.append(
                f"IP Address URL ({domain})"
            )

        # Too many subdomains

        if domain.count(".") >= 3:

            risks.append(
                f"Too many subdomains ({domain})"
            )

    return risks


# ---------------- Upload ----------------

uploaded_file = st.file_uploader(

    "📄 Upload Email (.txt)",

    type=["txt"]

)

email_text = ""

if uploaded_file is not None:

    email_text = uploaded_file.read().decode("utf-8")

    st.success(
        f"Loaded: {uploaded_file.name}"
    )


email_text = st.text_area(

    "Paste Email Content",

    value=email_text,

    height=250

)

analyze = st.button(
    "🔍 Analyze Email"
)
# ---------------- Analyze Email ----------------

if analyze:

    if email_text.strip() == "":
        st.warning("Please enter or upload an email first.")
        st.stop()

    # Machine Learning Prediction
    prediction, confidence = predict_email(email_text)

    # Extract URLs
    urls = re.findall(r'https?://\S+', email_text)

    if urls:
        st.warning(f"⚠ {len(urls)} URL(s) detected.")

    # VirusTotal Scan
    if urls:

        st.subheader("🌐 URL Reputation Scan")

        for url in urls:

            result = check_url(url)

            st.write(f"**{url}**")

            st.write(result)

            st.divider()

    # Local URL Analysis
    url_risks = analyze_urls(urls)

    if url_risks:

        st.error("🚨 Suspicious URL Indicators")

        for risk in url_risks:

            st.write("•", risk)

    # ---------------- Phishing Keywords ----------------

    phishing_keywords = [

        "urgent",
        "verify",
        "click here",
        "winner",
        "claim",
        "prize",
        "bank",
        "password",
        "otp",
        "gift card",
        "security alert",
        "limited time",
        "login",
        "update account",
        "account suspended",
        "confirm identity"

    ]

    matches = []

    lower_text = email_text.lower()

    for word in phishing_keywords:

        if word in lower_text:

            matches.append(word)

    if matches:

        st.warning(
            "⚠ Phishing Keywords Found:\n\n"
            + ", ".join(matches)
        )

    # ---------------- Risk Score ----------------

    risk_score = 0

    if prediction == 1:
        risk_score += 50

    risk_score += len(urls) * 10

    risk_score += len(matches) * 5

    risk_score += len(url_risks) * 10

    risk_score = min(risk_score, 100)

    # Save History
    save_history(
        prediction,
        risk_score,
        urls,
        matches
    )

    # ---------------- Results ----------------

    st.divider()

    st.header("📊 Scan Result")

    if prediction == 1:

        st.error("🚨 Suspicious Email Detected")

    else:

        st.success("✅ Email Appears Safe")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Risk Score",
            f"{risk_score}%"
        )

    with col2:

        st.metric(
            "Model Confidence",
            f"{round(confidence*100,2)}%"
        )

    st.progress(risk_score / 100)

    if risk_score >= 70:

        st.error("🔴 High Risk")

    elif risk_score >= 40:

        st.warning("🟡 Medium Risk")

    else:

        st.success("🟢 Low Risk")

    st.subheader("📋 Detection Reasons")

    if prediction == 1:
        st.write("• Machine Learning classified the email as Spam.")

    if urls:
        st.write(f"• {len(urls)} URL(s) detected.")

    if matches:
        st.write("• Phishing keywords: " + ", ".join(matches))

    if url_risks:

        for risk in url_risks:

            st.write("• " + risk)

    if not (prediction == 1 or urls or matches or url_risks):

        st.write("• No suspicious indicators detected.")
            # ---------------- PDF Report ----------------

    report_file = generate_report(
        prediction,
        risk_score,
        urls,
        matches,
        url_risks
    )

    with open(report_file, "rb") as pdf:

        st.download_button(
            label="📄 Download Security Report",
            data=pdf,
            file_name="Email_Security_Report.pdf",
            mime="application/pdf"
        )

# ---------------- History Dashboard ----------------

st.divider()

st.header("📊 Scan History Dashboard")

try:

    history = load_history()

    st.dataframe(
        history,
        use_container_width=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Scans",
            len(history)
        )

    spam_count = len(
        history[
            history["Prediction"] == "Spam"
        ]
    )

    safe_count = len(
        history[
            history["Prediction"] == "Safe"
        ]
    )

    with col2:

        st.metric(
            "Spam",
            spam_count
        )

    with col3:

        st.metric(
            "Safe",
            safe_count
        )

    st.subheader("📈 Scan Statistics")

    chart = history["Prediction"].value_counts()

    st.bar_chart(chart)

except Exception:

    st.info(
        "No scan history available yet."
    )