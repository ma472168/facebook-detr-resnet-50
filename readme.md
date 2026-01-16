

# 👁️ AI Object Detector

## 📝 Overview

This project is a lightweight, local desktop application that leverages **Computer Vision** to identify objects within images. Built with Python, it utilizes the **DETR (DEtection TRansformer)** model with a ResNet-50 backbone, developed by Facebook Research and hosted on Hugging Face.

Unlike traditional cloud-based solutions, this tool runs **100% locally** on your machine, ensuring privacy and eliminating the need for API keys or credits.

## ✨ Key Features

* **State-of-the-Art Model:** Uses Transformer architecture for accurate object detection.
* **User-Friendly Interface:** Built with **Gradio** for immediate visual feedback.
* **Detailed Output:** Provides confidence scores (probability percentages) for each detected entity.
* **Privacy First:** No data is sent to external servers; inference happens on your CPU/GPU.

## 📸 Demo
![Demo Screenshot](assets/demo.png)

## 🛠️ Tech Stack

* **Language:** Python 3
* **ML Framework:** PyTorch
* **Model Hub:** Hugging Face `transformers`
* **Model Architecture:** `facebook/detr-resnet-50`
* **GUI:** Gradio

## 🚀 Installation & Setup

Follow these steps to run the project locally on Windows:

### 1. Clone the repository
```bash
git clone [https://github.com/ma472168/facebook-detr-resnet-50.git](https://github.com/ma472168/facebook-detr-resnet-50.git)
cd facebook-detr-resnet-50
```

### 2. Create a Virtual Environment
It's recommended to use a virtual environment to manage dependencies.
```bash
python -m venv venv
.\venv\Scripts\activate
```


### 3. Install dependences
It's recommended to use a virtual environment to manage dependencies.
```bash
pip install -r requirements.txt
```


## ⚡ Usage

Run the main script to launch the local web server:


```bash
python app.py
```

The terminal will provide a local URL (usually `http://127.0.0.1:7860`). Open this link in your browser to start detecting objects!

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/ma472168/facebook-detr-resnet-50/issues).