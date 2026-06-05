# 🛡️ Spam + Link Safety Detector

A clean, responsive Streamlit web application designed to analyze SMS and WhatsApp messages for potential spam keywords and suspicious hyperlinks.

## 🚀 Live Demo
*(Optional: Once you deploy your app on Streamlit Cloud, paste the link here!)*
👉 [View Live Web App](https://streamlit.io)

---

## ✨ Features
- **Keyword Scan:** Checks messages against known spam trigger terms (e.g., "win", "free", "urgent", "lottery").
- **Link Verification:** Identifies risky link patterns, URL shorteners (like bit.ly), and untrusted top-level domains (like .xyz).
- **Dynamic Feedback:** Clean, color-coded dashboard indicators (Red for Spam, Yellow for Warnings, Green for Safe).
- **Confidence Rating:** Displays an estimated probability score based on the risk profile.

---

## 🛠️ Tech Stack
- **Language:** Python
- **Framework:** Streamlit (UI & App logic)
- **Styling:** Custom Embedded HTML/CSS

---

## 💻 Local Setup & Installation

Follow these steps to run the application locally on your machine:

### 1. Clone the Repository
https://github.com/Tanisha198/Spam-link-Detector



### 2. Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Make sure you install the required packages listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application
```bash
streamlit run app.py
```

---

