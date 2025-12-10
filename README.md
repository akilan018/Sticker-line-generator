# 🎨 AI Sticker Generator

A lightweight, Python-based web application that converts text descriptions into high-quality, die-cut vinyl sticker designs in real-time. Built using **Streamlit** and the **Pollinations.ai** API.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-ff4b4b)
![API](https://img.shields.io/badge/API-Pollinations.ai-green)

## 📖 Overview
This project demonstrates how to integrate external Generative AI APIs into a clean, user-friendly frontend. The application takes a user's raw text idea, enhances the prompt programmatically to ensure a specific "sticker" aesthetic (die-cut, vector style, white border), and fetches the generated image dynamically.

## 🚀 Key Features
* **Text-to-Image Generation:** Instantly turns text prompts into visual assets.
* **Automatic Prompt Engineering:** The code automatically injects keywords like *"die-cut vinyl sticker"* and *"white border"* to ensure consistent, high-quality results without the user needing to be an expert prompter.
* **No API Key Required:** Utilizes open-source generation endpoints for easy accessibility.
* **Clean UI:** Minimalist interface built with Streamlit.

## 🛠️ Tech Stack
* **Language:** Python
* **Frontend:** Streamlit
* **Utilities:** `urllib` (for URL encoding)
* **API:** Pollinations.ai (Image Generation)

## 💻 How It Works
1.  **Input:** The user types a creative description (e.g., "A cyberpunk coffee cup").
2.  **Processing:** The script appends specific style modifiers to the string to enforce the sticker look.
3.  **Request:** The prompt is URL-encoded and sent to the image generation API.
4.  **Rendering:** Streamlit renders the returned image URL directly in the application.

## ⚙️ Installation & Run
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/sticker-generator.git](https://github.com/yourusername/sticker-generator.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install streamlit
    ```
3.  **Run the app:**
    ```bash
    streamlit run app.py
    ```

## 📸 !
![Uploading image.png…]()


* **Input:** "A grumpy cat saying Monday Again"
* **Output:** A high-resolution, die-cut sticker image of a grumpy cat suitable for printing.
