
import streamlit as st
import joblib

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

from src.threat_analysis import analyze_threat


# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("models/phishing_model.pkl")


model = load_model()


# Page configuration
st.set_page_config(
    page_title="PhishGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# Header
st.title("🛡️ PhishGuard AI")
st.subheader("AI-Powered Phishing Email Detection")
st.write(
    "Analyze email messages using machine learning "
    "and rule-based threat indicators."
)

st.divider()


# Email input
st.header("📧 Email Analysis")

subject = st.text_input(
    "Email Subject",
    placeholder="Enter email subject..."
)

sender = st.text_input(
    "Sender Email (Optional)",
    placeholder="example@email.com"
)

email_body = st.text_area(
    "Email Message",
    height=250,
    placeholder="Paste the email message here..."
)


# Analyze button
if st.button("🔍 Analyze Email", type="primary"):

    if not subject.strip() and not email_body.strip():
        st.warning("Please enter an email subject or message.")

    else:
        email_text = subject + " " + email_body

        # Machine learning prediction
        prediction = model.predict([email_text])[0]
        probabilities = model.predict_proba([email_text])[0]

        # Find probability associated with predicted class
        class_index = list(model.classes_).index(prediction)
        confidence = probabilities[class_index] * 100

        # Threat analysis
        findings = analyze_threat(email_text)

        st.divider()
        st.header("📊 Analysis Results")

        if prediction == 1:
            st.error("🚨 PHISHING EMAIL DETECTED")
            st.write("The model classified this email as phishing.")

        elif findings:
            st.success("✅ LIKELY LEGITIMATE EMAIL")
            st.write("The model classified this email as legitimate.")

            non_url_findings = [
                finding for finding in findings
                if finding["category"] != "URLs Detected"
            ]

            if non_url_findings:
                st.warning(
                    "⚠️ CAUTION: Suspicious indicators were detected "
                    "despite the legitimate classification. "
                    "Verify the sender and requested information "
                    "before taking action."
                )
            else:
                st.info(
                    "ℹ️ A URL was detected. Its presence alone "
                    "does not establish that the email is malicious. "
                    "Verify the destination before opening it."
                )

        

        else:
            st.success("✅ LIKELY LEGITIMATE EMAIL")
            st.write("The model classified this email as legitimate.")



        st.metric(
            "Model Confidence",
            f"{confidence:.2f}%"
        )

        st.caption(
            "Confidence is the model's estimated probability "
            "for its predicted class, not a guarantee of safety."
        )

        # Threat indicators
        st.subheader("⚠️ Suspicious Indicators")

        if findings:
            for finding in findings:
                st.warning(
                    f"**{finding['category']}**: "
                    f"{', '.join(finding['matches'])}"
                )
        else:
            st.info("No configured suspicious indicators detected.")

        # Recommendations
        st.subheader("🛡️ Security Recommendations")

        non_url_findings = [
            finding for finding in findings
            if finding["category"] != "URLs Detected"
        ]

        if prediction == 1 or non_url_findings:
            st.write("- Do not click suspicious links.")
            st.write("- Do not provide passwords or financial information.")
            st.write("- Verify the sender through an independent channel.")
            st.write("- Report the message to your security administrator.")

        elif findings:
            st.write("- A URL was detected. Verify its destination before opening.")
            st.write("- Do not enter sensitive information on unverified websites.")
            st.write("- Verify unexpected requests independently.")

        else:
            st.write("- No configured phishing indicators were detected.")
            st.write("- Still verify unexpected requests independently.")
            st.write("- Avoid opening unexpected attachments.")

        st.caption(
                    "This tool provides automated screening, not a definitive "
                    "security verdict. Always verify suspicious messages."
                )


# Footer
st.divider()
st.caption(
    "PhishGuard AI | IT113 Information Assurance & Security II"
)
