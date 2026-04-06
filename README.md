# 🧠 AI Image Caption Generator (Streamlit)

## 🚀 Overview

The AI Image Caption Generator is a web application that uses deep learning to automatically generate captions for images. Users can upload an image, and the system will produce a meaningful textual description using a pretrained AI model.

---

## 💡 Features

* 📤 Upload images (JPG, PNG, JPEG)
* 🧠 AI-powered caption generation
* ⚡ Fast and simple UI using Streamlit
* 🔥 Uses pretrained transformer model (no training required)
* 💻 Runs locally on CPU (GPU optional)

---

## 🛠️ Tech Stack

* Python 3.12
* Streamlit
* PyTorch
* Hugging Face Transformers
* Pillow (PIL)

---

## 🧠 Model Used

* `nlpconnect/vit-gpt2-image-captioning`
* Combines:

  * Vision Transformer (ViT) → Image understanding
  * GPT-2 → Text generation

---

## 📂 Project Structure

```
ai-image-caption/
│
├── app.py              # Streamlit UI
├── model.py            # AI model logic
├── requirements.txt    # Dependencies
└── README.md
```

---

## ▶️ How to Run

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/ai-image-caption.git
cd ai-image-caption
```

### 2️⃣ Install dependencies

```
py -m pip install -r requirements.txt
```

### 3️⃣ Run the app

```
py -m streamlit run app.py
```

### 4️⃣ Open in browser

```
http://localhost:8501
```

---

## ⚠️ Important Notes

* First run will download the model (~500MB–1GB)
* Requires internet connection initially
* Works on Windows, Mac, and Linux
* May take time on first run depending on system

---

## 🧪 Example Usage

1. Upload an image
2. Click "Generate Caption"
3. View AI-generated description

---

## 🎯 Use Cases

* Image understanding
* Accessibility (image descriptions for visually impaired users)
* Content tagging and automation
* AI portfolio projects

---

## 🚀 Future Improvements

* Generate multiple captions
* Save caption history
* Add voice output
* Deploy online (Streamlit Cloud / Render)

---

## 🙌 Acknowledgements

* Hugging Face Transformers
* PyTorch
* Open-source AI community

