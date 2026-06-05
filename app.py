import streamlit as st

# ================= UI CONFIG =================
st.set_page_config(page_title="Spam Detector", page_icon="🛡", layout="centered")

# ================= CUSTOM CSS =================
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
    }

    .title {
        text-align: center;
        font-size: 34px;
        font-weight: bold;
        color: #38bdf8;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        margin-bottom: 30px;
    }

    .result-box {
        padding: 15px;
        border-radius: 10px;
        margin-top: 10px;
        font-weight: bold;
    }

    /* Red styling for Spam */
    .spam {
        background-color: #7f1d1d;
        color: #fca5a5;
        border: 1px solid #ef4444;
    }

    /* Yellow/Orange styling for Warning */
    .maybe {
        background-color: #78350f;
        color: #fde68a;
        border: 1px solid #f59e0b;
    }

    /* Green styling for Safe */
    .safe {
        background-color: #064e3b;
        color: #6ee7b7;
        border: 1px solid #10b981;
    }
    </style>
""", unsafe_allow_html=True)

# ================= TITLE =================
st.markdown("<div class='title'>🛡 Spam + Link Safety Detector</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Check if a message is spam or risky link</div>", unsafe_allow_html=True)

# ================= INPUT =================
# Native Streamlit container with a clean border instead of HTML cards
with st.container(border=True):
    message = st.text_area("Enter WhatsApp / SMS Message")

# ================= SPAM WORDS =================
spam_words = ["win", "prize", "free", "urgent", "cash", "lottery", "offer", "click"]

def check_spam(text):
    text = text.lower()
    score = 0
    reasons = []

    for word in spam_words:
        if word in text:
            score += 1
            reasons.append(f"⚠ Contains suspicious word: {word}")

    if score >= 2:
        return "🚫 Spam", reasons, 90 + score
    elif score == 1:
        return "⚠ Maybe Spam", reasons, 60
    else:
        return "✔ Not Spam", reasons, 20

def check_link(text):
    if "http" in text or "www" in text:
        if "bit.ly" in text or "tinyurl" in text:
            return "⚠ Suspicious Link (Short URL detected)"
        elif ".xyz" in text or ".click" in text:
            return "⚠ High Risk Domain"
        else:
            return "✔ Link Found (Unknown safety)"
    return "No Link Found"

# ================= BUTTON =================
if st.button("🔍 Analyze Message"):

    spam_result, reasons, confidence = check_spam(message)
    link_result = check_link(message)

    # Native Streamlit container with a clean border instead of HTML cards
    with st.container(border=True):
        st.subheader("📊 Result")

        # Dynamic Color Allocation
        if "🚫 Spam" in spam_result:
            st.markdown(f"<div class='result-box spam'>{spam_result}</div>", unsafe_allow_html=True)
        elif "⚠ Maybe Spam" in spam_result:
            st.markdown(f"<div class='result-box maybe'>{spam_result}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='result-box safe'>{spam_result}</div>", unsafe_allow_html=True)

        st.write(f"Confidence: **{confidence}%**")

        st.write("### 🔗 Link Check")
        st.info(link_result)

        st.write("### 🧠 Reasons")
        if reasons:
            for r in reasons:
                st.write("•", r)
        else:
            st.write("No suspicious patterns found")
