````markdown
# 🚀 Project Setup Guide

This project uses Python and requires environment setup with API keys for **OpenAI**, **Google**, and **Hugging Face** integrations.



## ⚙️ Step 1: Create and Activate Virtual Environment

Create a virtual environment named **`virtual`**:

### For Windows:
```bash
python -m venv virtual
virtual\Scripts\activate
````

### For macOS/Linux:

```bash
python3 -m venv virtual
source virtual/bin/activate
```

---

## 🗝️ Step 2: Create `.env` File

Inside the project root directory, create a file named `.env` and add the following lines:

```bash
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
HUGGINGFACEHUB_API_TOKEN=your_huggingface_api_token_here
```

> ⚠️ **Do not share your `.env` file publicly.**
> It contains sensitive API credentials.
> This file is ignored by Git using the `.gitignore` file.

---

## 📦 Step 3: Install Required Dependencies

Make sure your virtual environment is **activated**, then install the dependencies:

```bash
pip install -r requirements.txt
```

This installs all required packages listed in `requirements.txt`.

---

## ▶️ Step 4: Run Your Project

Once the environment is ready, you can start your application (adjust this command as needed):

```bash
python main.py
```

---

## 🧹 Optional Cleanup

To deactivate your virtual environment:

```bash
deactivate
```


