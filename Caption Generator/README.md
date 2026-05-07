# 🤖 AI Image Caption Generator

A beautiful, AI-powered image captioning web app using Deep Learning concepts (CNN + RNN pipeline) via the local Transformers library.

---

## 📁 File Structure

```text
Caption Generator/
├── backend/
│   └── app.py       ← Python Flask Backend (BLIP Model)
├── frontend/
│   ├── index.html   ← Main HTML structure
│   ├── style.css    ← All styles (dark theme, animations, layout)
│   └── app.js       ← JavaScript logic (upload, API call, results)
└── README.md        ← This file
```

---

## 🚀 Setup & Run

### Step 1 — Backend Setup
Make sure you have Python installed. Open your terminal in the `backend` directory and install the required dependencies:
```bash
pip install flask flask-cors transformers pillow torch
```

Start the backend server:
```bash
python app.py
```
*(The first time you run this, it will download the BLIP model, which may take a few minutes).*

### Step 2 — Frontend Setup
Simply open `frontend/index.html` in your web browser. 
*(Alternatively, you can serve it via a local development server like Live Server or `python -m http.server`).*

---

## 🆓 Models Used

| Model | Purpose | Cost |
|---|---|---|
| `Salesforce/blip-image-captioning-base` | Image → Caption Generation | FREE (runs locally) |

---

## ✨ Features

- 📤 **Drag & Drop** image upload (PNG, JPG, WEBP)
- 🎨 **4 Caption Styles**: Descriptive, Poetic, Technical, Social Media
- 🏷️ **Auto Keyword Tags** extracted from the image
- 📋 **One-click Copy** for generated captions
- 🔄 **CNN → RNN Pipeline** visualization
- 💜 **Dark theme** with glassmorphism and animated background grid

---

## 🧠 How It Works (Deep Learning Concepts)

| Stage | Component | Role |
|---|---|---|
| 1 | **CNN Encoder** | Extracts visual feature maps from the image |
| 2 | **Feature Vector** | Compact representation of image content |
| 3 | **RNN Decoder** | Generates word sequences from features |
| 4 | **Caption Output** | Natural language description |

In this project, the BLIP model acts as the CNN+RNN pipeline — it encodes the image and decodes it into natural language, mimicking the classic Show and Tell architecture.

---

## 🛠️ Technologies Used

- **HTML5 / CSS3 / Vanilla JS** — No frameworks needed
- **Transformers & PyTorch** — Local AI Model Loading
- **Flask** — Python Backend API
- **Syne & DM Mono** — Google Fonts
- **Tabler Icons** — Icon library