# 📄 AI Report Critiquer

An interactive web application built with **Streamlit** and the **OpenAI API** that analyzes academic reports and generates structured, high-quality feedback.

This project is designed for students, researchers, and developers who want fast, consistent critique of academic writing using AI.

---

##  Features

* 📥 Upload academic reports (`.pdf` or `.txt`)
* 🧠 AI-powered structured critique
* 📊 Output includes:

  * Summary
  * Strengths
  * Weaknesses (with examples)
  * Evaluation scores (Clarity, Methodology, Evidence, Logic)
  * Actionable improvements
  * Overall rating
* 🎨 Modern UI:

  * Custom background image
  * Glassmorphism (blurred glass effect)
  * Styled inputs, buttons, and uploader

---

### 1. Main Interface

*Shows layout and design*

```
assets/main_ui.png
```

### 2. Upload + Input Section

*Shows how users interact*

```
assets/upload_section.png
```

### 3. Analysis Output (MOST IMPORTANT)

*Demonstrates real value of the app*

```
assets/results.png
```

## 🛠️ Tech Stack

* **Frontend/UI:** Streamlit
* **Backend:** Python
* **AI Model:** Gemini(`gemini-2.5-flash`)
* **PDF Parsing:** PyPDF2
* **Environment Variables:** python-dotenv

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-report-critiquer.git
cd ai-report-critiquer
```

### 2. Create virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 API Key Setup (CRITICAL)

This app requires an **Gemini API key** to function.

### ⚠️ Security Rules

* ❌ NEVER commit your API key to GitHub
* ❌ NEVER hardcode it in your Python files
* ✅ ALWAYS use environment variables

---

### 🔑 Step-by-step setup

#### 1. Create a `.env` file in your root folder:

```env
GEMINI_API_KEY=your_api_key_here
```

---

#### 2. Ensure `.env` is ignored by Git

Create or update `.gitignore`:

```bash
.env
```

---

#### 3. Load it in your code

```python
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("OPENAI_API_KEY")
```

---

#### 4. Safety check (recommended)

```python
if not GEMINI_API_KEY:
    st.error("Missing OpenAI API key. Please add it to your .env file.")
    st.stop()
```

---

## ▶️ Running the App

```bash
streamlit run main.py
```

Then open:

```
http://localhost:8501
```

---

## 📂 Project Structure

```
project/
│── main.py                # Main application
│── .env                   # API key (NOT committed)
│── .gitignore
│── requirements.txt
│── assets/                # Screenshots/images
│── README.md
```

---

## 🧠 How It Works

1. User uploads a `.pdf` or `.txt` file
2. Text is extracted:

   * PDF → PyPDF2
   * TXT → direct decoding
3. A structured prompt is created
4. OpenAI API processes the content
5. Structured critique is returned and displayed

---

## ✍️ Prompt Design

The model is guided with a structured format:

* Summary (2–3 sentences)
* Strengths (bullet points)
* Weaknesses (with examples)
* Evaluation (1–5 scale):

  * Clarity
  * Methodology
  * Evidence
  * Logic
* Improvements (actionable)
* Overall score

### Why this matters:

* Ensures consistent output
* Reduces verbosity
* Improves reliability

---

## 🎨 UI & Styling

Custom CSS is used for:

### Background Image

* Pulled from Unsplash CDN
* Full-screen responsive

### Glassmorphism Effect

* `backdrop-filter: blur(...)`
* Semi-transparent container
* Soft borders + shadows

### Styled Components

* File uploader (custom look)
* Text input fields
* Buttons with hover effects

Main function:

```python
set_bg_and_glass(image_url)
```

---

## ⚠️ Known Limitations

* Large PDFs may exceed token limits
* Output quality depends on input quality
* Requires internet + API access
* Streamlit CSS can break with updates

---

## 💡 Best Practices Used

* Environment variable security
* Structured prompt engineering
* Token-efficient design
* Error handling for missing inputs
* Clean UI separation (logic vs styling)

---

## 🔮 Future Improvements

* Export feedback as PDF
* Drag-and-drop enhanced uploader
* Multi-language support
* Better layout (centered card UI)
* Response streaming
* Cost optimization (token reduction)

---

## 📌 Screenshot Priority (for portfolio)

If showcasing this project:

1. ✅ Analysis output (MOST important)
2. ✅ Upload interaction
3. ✅ Overall UI
4. ❌ Skip setup/install screenshots

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repo
2. Create a feature branch
3. Submit a pull request

---

## 📜 License

MIT License

---

## 💡 Acknowledgements

* Gemini API
* Streamlit
* PyPDF2
* Unsplash (background images)

---

## ⚡ Final Notes

* This project is safe to publish **as long as your `.env` file is not included**
* Anyone using this project must provide **their own OpenAI API key**
* Designed to be:

  * lightweight
  * modular
  * portfolio-ready

---
