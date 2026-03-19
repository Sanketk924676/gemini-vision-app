# 🧠 Gemini Computer Vision Application

## 🚀 Overview

This project is a **Multimodal AI application** built using **Google Gemini (Generative AI)** and **Streamlit**.
It allows users to upload an image and provide a text prompt, and the system generates intelligent responses by understanding both inputs simultaneously.

---

## ✨ Features

* 🖼 Upload images (JPG, JPEG, PNG, JFIF)
* 💬 Ask questions about the uploaded image
* 🤖 AI-powered responses using Gemini 1.5 Flash
* ⚡ Fast and interactive UI with Streamlit
* 🔐 Secure API key management using `.env`

---

## 🧠 How It Works

1. User uploads an image
2. User enters a prompt (question/instruction)
3. The app sends both inputs to the Gemini API
4. Gemini processes **text + image (multimodal input)**
5. The generated response is displayed in the UI

---

## 🛠 Tech Stack

* Python
* Streamlit
* Google Generative AI (Gemini 1.5 Flash)
* Pillow (PIL)
* python-dotenv

---

## 📂 Project Structure

```
CV_PROJECT/
│── app.py
│── README.md
│── requirements.txt
│── .env
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Sanketk924676/CV-Project.git
cd CV-Project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API Key

Create a `.env` file in the root directory and add:

```
GOOGLE_API_KEY=your_api_key_here
```

### 4. Run the Application

```bash
streamlit run app.py
```

---

## 📌 Example Use Cases

* Image understanding and analysis
* Visual question answering
* Document or invoice analysis
* AI-powered assistants

---

## ⚠️ Known Limitations

* Requires a valid Gemini API key
* Response quality depends on image clarity
* Basic error handling (can be improved)

---

## 🔥 Future Improvements

* Add better UI/UX
* Improve error handling
* Support multiple image inputs
* Add chat/history functionality
* Deploy on cloud (Streamlit Cloud / AWS)

---

## 👨‍💻 Author

**Sanket Kerannavar**
GitHub: https://github.com/Sanketk924676

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
