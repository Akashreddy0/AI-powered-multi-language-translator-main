# 🌍 AI Multi-Language Translator (Frontend + Backend)

This repository contains **two integrated projects**:

1. **Frontend Project** – An interactive anime-style web UI with voice input/output, dark mode, copy & download features.
2. **Backend Project** – A Flask-based REST API that handles multi-language text translation using `deep-translator`.

Together, they form a complete **AI-powered Multi-Language Translator Web Application**.

---

## ✨ Features

### 🎨 Frontend (index.html)

* 🧠 Clean & animated **Anime UI**
* 🌙 Dark / Light mode toggle
* 🎤 Voice input (Speech Recognition)
* 🌍 Multiple language selection
* 🔊 Text-to-Speech output with lip-sync animation
* 📋 Copy translated text
* 🎧 Download translated voice
* ⚡ Fast & responsive design

### ⚙️ Backend (app.py)

* 🚀 Flask REST API
* 🌐 Supports multiple world languages
* 🔁 JSON-based communication
* 🛡️ Error handling for empty/invalid input
* 🧩 Easy to extend

---

## 📂 Project Structure

```
AI-Multi-Language-Translator/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
└── README.md
```

---

## 🧪 Technologies Used

| Layer        | Technology                 |
| ------------ | -------------------------- |
| Frontend     | HTML, CSS, JavaScript      |
| UI Effects   | Anime-style animations     |
| Voice Input  | Web Speech API             |
| Voice Output | Speech Synthesis API       |
| Backend      | Python Flask               |
| Translation  | deep-translator (MyMemory) |

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2️⃣ Run Backend (Flask API)

```bash
cd backend
pip install flask deep-translator
python app.py
```

➡️ Backend will run at:

```
http://127.0.0.1:5000
```

---

### 3️⃣ Run Frontend

Option 1 (Recommended):

* Place `index.html` inside `templates/` folder
* Flask will auto-load it

Option 2:

* Open `index.html` directly in browser
* Make sure backend is running

---

## 🔄 API Endpoint

### POST `/translate`

**Request Body (JSON):**

```json
{
  "text": "Hello World",
  "source_lang": "en",
  "target_lang": "hi"
}
```

**Response:**

```json
{
  "translated_text": "नमस्ते दुनिया"
}
```

---

## 🌐 Supported Languages (Sample)

English, Hindi, French, Spanish, German, Italian, Portuguese, Russian, Japanese, Chinese, Korean, Arabic, Tamil, Telugu, Marathi, Bengali, Urdu & more.

---

## 🛠️ Future Improvements

* 🎭 Real anime avatar with AI lip-sync
* 📱 Mobile app version
* ☁️ Cloud deployment (Render / Vercel)
* 🤖 AI-based translation (LLMs)

---

## 👨‍💻 Author

**Mukul Pandey**
📌 B.Tech AI Student
💡 Passionate about AI, Web & Voice-based Applications

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 🧑‍💻 Contribute

---

### 🚀 Happy Coding!
