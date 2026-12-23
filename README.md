# Text Summarizer using T5

## About the Project

Text Summarizer is a web-based application that generates concise summaries from lengthy text using a fine-tuned **T5 (Text-to-Text Transfer Transformer)** model.

The application uses a deep learning model for abstractive text summarization and provides a simple web interface where users can enter text and receive an automatically generated summary.

## Features

- Automatic text summarization using a fine-tuned T5 model.
- Abstractive summarization to generate meaningful summaries.
- FastAPI-based backend.
- Simple and user-friendly web interface.
- Jinja2 for HTML template rendering.
- REST API endpoint for generating summaries.

## Tech Stack

- **Programming Language:** Python
- **Deep Learning Model:** T5 (Transformer)
- **Framework:** Hugging Face Transformers, PyTorch
- **Backend:** FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Template Engine:** Jinja2

## Project Structure

```text
Text-Summarizer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── saved_summary_model/
    ├── config.json
    ├── tokenizer_config.json
    └── model files
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AnshikaSrivastava712/Text-Summarizer.git
```

### 2. Navigate to the Project Directory

```bash
cd Text-Summarizer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app:app --reload
```

If everything is configured correctly, the server will start at:

```text
http://127.0.0.1:8000
```

### 7. Open the Application

Open your browser and visit:

**Web Application:**
http://127.0.0.1:8000

**API Documentation (Swagger UI):**
http://127.0.0.1:8000/docs

You can now enter lengthy text into the application and generate its summary.

### 8. Stop the Server

To stop the running application, press:

```text
CTRL + C
```

## How It Works

1. The user enters a dialogue or lengthy text into the web interface.
2. The input text is cleaned and preprocessed.
3. The tokenizer converts the input into model-compatible tokens.
4. The fine-tuned T5 model generates a concise summary.
5. The generated summary is displayed on the web interface.

## API Endpoint

**POST** `/summarize/`

Example Request:

```json
{
  "dialogue": "Enter your text here..."
}
```

Example Response:

```json
{
  "summary": "Generated summary appears here."
}
```

## Future Improvements

- Support for PDF and document summarization.
- Download generated summaries.
- Improve summarization quality and processing speed.
- Deploy the application online.

## Author

**Anshika Srivastava**

GitHub: [AnshikaSrivastava712](https://github.com/AnshikaSrivastava712)