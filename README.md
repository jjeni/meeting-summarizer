
# 📝 Meeting Summarizer CLI

A Python-based Command Line Interface (CLI) tool that ingests a meeting transcript (`.txt` file) and generates a concise bullet-point summary using OpenAI's API.

This project demonstrates clean CLI design, modular Python structure, and real-world AI integration.

---

## 📂 Project Structure

```
meeting-summarizer-cli/
│
├── src/
│   ├── __init__.py
│   └── summarizer.py
│
├── .env.example
├── .gitignore
├── meeting.txt
├── meeting-output.txt
├── requirements.txt
└── summarize.py
```

---

## 🚀 Features

- Simple and clean CLI interface
- Uses OpenAI API for summarization
- Converts long, raw meeting transcripts into short bullet points
- Environment-based API key handling
- Easy to extend (actions, decisions, JSON output)

---

## 🛠 Tech Stack

- Python 3.9+
- OpenAI API
- argparse
- python-dotenv

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/meeting-summarizer-cli.git
cd meeting-summarizer-cli
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file in the root directory:

```text
OPENAI_API_KEY=your_openai_api_key_here
```

You can copy from the example:

```bash
cp .env.example .env
```

---

## ▶ Usage

Run the CLI tool with a meeting transcript:

```bash
python summarize.py meeting.txt
```

---

## 📥 Input Example (`meeting.txt`)

```text
The team discussed frontend progress and backend API status.
They agreed to launch the MVP by the end of August.
Weekly sync meetings will be held every Monday.
```

---

## 📤 Output Example

```text
• Frontend and backend progress were reviewed
• MVP launch planned for end of August
• Weekly sync meetings scheduled for Mondays
```

You can redirect output to a file:

```bash
python summarize.py meeting.txt > meeting-output.txt
```

---

## 🧠 How It Works

1. CLI reads the transcript file
2. Text is sent to OpenAI API
3. AI summarizes the content into bullet points
4. Summary is printed to the terminal

---

## 📌 Resume Description

> Built a Python-based CLI tool that summarizes meeting transcripts into concise bullet points using OpenAI’s API, featuring modular architecture, environment-based configuration, and production-ready CLI design.

---

## 📄 License

MIT License
