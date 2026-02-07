# YouTube Video Chat (Gemini + Streamlit)

This project lets you ask questions about a YouTube video's transcript using Google Gemini, LangChain, and a Streamlit UI.

## Features
- Fetches YouTube transcript
- Splits and embeds text
- Stores embeddings in FAISS vector DB
- Retrieves relevant context
- Answers questions using Gemini LLM
- Simple Streamlit frontend

## Project Structure

```
YouTubeProject/
  app.py
  youtube_chat_backend.py
  .env
  requirements.txt
```

## Setup

### 1. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create `.env` file:

```
GOOGLE_API_KEY=YOUR_KEY_HERE
```

## Run the App

```bash
streamlit run app.py
```

Then open the browser URL shown (usually http://localhost:8501).

## Usage

1. Paste YouTube video URL
2. Enter your question
3. Click **Ask**
4. The app answers from the transcript context

## Notes

- Works only if the video has captions/transcript available.
- First query may be slower due to embedding creation.
