from flask import Flask, render_template, request
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()


def analyse_sentiment(review):
    """Classify a review using VADER's compound sentiment score."""
    score = analyzer.polarity_scores(review)["compound"]

    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    return "Neutral"


def explain_sentiment(review, sentiment):
    """Give a simple explanation and show words that may signal the tone."""
    words = review.lower().replace("!", " ").replace(".", " ").replace(",", " ").split()

    positive_words = {
        "good", "great", "excellent", "amazing", "awesome", "love", "loved",
        "best", "perfect", "happy", "wonderful", "fantastic", "nice",
        "beautiful", "comfortable", "fast", "useful", "recommend", "easy"
    }
    negative_words = {
        "bad", "poor", "worst", "hate", "hated", "terrible", "awful",
        "disappointed", "broken", "slow", "ugly", "difficult", "problem",
        "waste", "expensive", "uncomfortable", "useless", "late", "damaged"
    }

    found_positive = [word.strip("!?.,:;()[]{}\"'") for word in words
                      if word.strip("!?.,:;()[]{}\"'") in positive_words]
    found_negative = [word.strip("!?.,:;()[]{}\"'") for word in words
                      if word.strip("!?.,:;()[]{}\"'") in negative_words]

    if sentiment == "Positive":
        if found_positive:
            return "Positive wording found: " + ", ".join(dict.fromkeys(found_positive)) + "."
        return "The overall language sounds positive according to the sentiment score."
    if sentiment == "Negative":
        if found_negative:
            return "Negative wording found: " + ", ".join(dict.fromkeys(found_negative)) + "."
        return "The overall language sounds negative according to the sentiment score."
    return "The wording appears balanced, mixed, or emotionally neutral."


@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    error = None

    if request.method == "POST":
        typed_reviews = request.form.get("reviews", "").strip()
        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename:
            try:
                df = pd.read_csv(uploaded_file)
                if df.empty or len(df.columns) == 0:
                    raise ValueError("The CSV file is empty.")
                column = "review" if "review" in df.columns else df.columns[0]
                reviews = df[column].dropna().astype(str).tolist()
            except Exception:
                reviews = []
                error = "Could not read that CSV. Please upload a valid CSV file."
        else:
            reviews = typed_reviews.splitlines() if typed_reviews else []

        if not error:
            for review in reviews:
                review = review.strip()
                if review:
                    sentiment = analyse_sentiment(review)
                    results.append({
                        "review": review,
                        "sentiment": sentiment,
                        "reason": explain_sentiment(review, sentiment)
                    })

            if not results:
                error = "Please enter at least one review or upload a CSV file."

    total = len(results)
    positive = sum(item["sentiment"] == "Positive" for item in results)
    negative = sum(item["sentiment"] == "Negative" for item in results)
    neutral = sum(item["sentiment"] == "Neutral" for item in results)

    positive_percent = round(positive / total * 100, 1) if total else 0
    negative_percent = round(negative / total * 100, 1) if total else 0
    neutral_percent = round(neutral / total * 100, 1) if total else 0

    if not total:
        summary = "Your review insights will appear here after analysis."
    elif positive > negative and positive > neutral:
        summary = "Customers are mostly happy with this product. Keep up the good work! 🌟"
    elif negative > positive and negative > neutral:
        summary = "Customers have raised concerns. Review the feedback to find areas to improve. 🔧"
    elif neutral >= positive and neutral >= negative:
        summary = "Most reviews are neutral. More detailed customer feedback may reveal what to improve. 💬"
    else:
        summary = "Customer opinions are mixed. Explore each review to understand what people like and dislike. ⚖️"

    return render_template(
        "index.html",
        results=results,
        total=total,
        positive=positive,
        negative=negative,
        neutral=neutral,
        positive_percent=positive_percent,
        negative_percent=negative_percent,
        neutral_percent=neutral_percent,
        summary=summary,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
