# TransLingua 🌍

A lightweight language-translation web app built with **Python**, **Streamlit**, and **deep-translator**.

## Features

- Translate text between 11 configured languages.
- Select source and target languages from the interface.
- Uses the Google Translate service through the `deep-translator` package.
- Displays the translated text directly in the Streamlit app.

### Supported languages

English, Tamil, Hindi, French, Spanish, German, Chinese (Simplified), Japanese, Korean, Arabic, and Russian.

## Requirements

- Python 3.9 or newer
- Internet connection (translation requests use an online translation service)

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/srijay-2312/TransLingua.git
   cd TransLingua
   ```

2. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run translang.py
   ```

Streamlit will print the local URL to open in your browser (usually `http://localhost:8501`).

## Project structure

```text
TransLingua/
├── translang.py       # Streamlit interface and translation logic
├── requirements.txt  # Runtime dependencies
└── README.md          # Project documentation
```

## Notes

- Translation requires an active internet connection and availability of the upstream translation service.
- Do not submit confidential or sensitive text to a third-party translation service.
- Translation quality and language availability are determined by the upstream service.

## License

No license file is currently included. Contact the repository owner before reusing or redistributing this project.
