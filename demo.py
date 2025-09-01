import tweepy
from textblob import TextBlob
import os
from dotenv import load_dotenv
import csv
import matplotlib.pyplot as plt
from collections import Counter

# Load environment variables
load_dotenv()
bearer_token = os.getenv("BEARER_TOKEN")

# Authenticate with Twitter API v2
client = tweepy.Client(bearer_token=bearer_token, wait_on_rate_limit=True)

# Search recent tweets (API v2)
query = "Trump lang:en -is:retweet"
tweets = client.search_recent_tweets(query=query, max_results=10, tweet_fields=["text"])

# Track sentiment counts
sentiment_counts = Counter()

# Save to CSV
with open("tweets_sentiment.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Tweet", "Polarity", "Subjectivity", "Sentiment"])

    for tweet in tweets.data:
        text = tweet.text
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity
        subjectivity = analysis.sentiment.subjectivity

        if polarity > 0.1:
            sentiment = "Positive"
        elif polarity < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        sentiment_counts[sentiment] += 1
        writer.writerow([text, polarity, subjectivity, sentiment])

print("✅ Tweets analyzed & saved to tweets_sentiment.csv")

# --- Visualization ---
labels = sentiment_counts.keys()
sizes = sentiment_counts.values()

# Pie chart
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title("Sentiment Distribution of Tweets")
plt.savefig("sentiment_pie_chart.png")   # Save as image
plt.show()

# Bar chart
plt.figure(figsize=(6, 4))
plt.bar(labels, sizes, color=['green', 'red', 'gray'])
plt.xlabel("Sentiment")
plt.ylabel("Number of Tweets")
plt.title("Sentiment Analysis Results")
plt.savefig("sentiment_bar_chart.png")   # Save as image
plt.show()
