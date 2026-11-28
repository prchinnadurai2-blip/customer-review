# ✨ ReviewIQ – AI-Powered Customer Review Analyzer

ReviewIQ is a public website built with Python Flask. It analyzes customer product reviews and classifies them as Positive, Negative, or Neutral.

## 🌟 Features
- Enter multiple reviews (one review per line)
- Upload a CSV file of reviews
- Positive, negative, and neutral sentiment classification
- Simple explanation for each result
- Dashboard with review counts and percentages
- Responsive black-and-gold design with emojis

## 🧰 Technologies
- Python
- Flask
- VADER Sentiment Analysis
- Pandas
- HTML and CSS
- Render (deployment)

## 📁 Project structure
```text
ReviewIQ/
├── app.py
├── requirements.txt
├── Procfile
├── README.md
└── templates/
    └── index.html
```

## ▶️ Run locally
1. Install Python.
2. Open a terminal in the project folder.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Start the website:

   `python app.py`

5. Open `http://127.0.0.1:5000` in your browser.

## 📄 CSV format
Use a CSV file with a column named `review`, for example:

```csv
review
"This product is excellent!"
"The quality is poor."
"The parcel arrived today."
```

If the file does not contain a `review` column, ReviewIQ reads the first column.

## 🚀 Deploy on Render
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

## ⚠️ Note
Sentiment classification is an automated estimate and may not understand every joke, context, or language. The short explanations are based on a small set of common English words and the overall sentiment score.
