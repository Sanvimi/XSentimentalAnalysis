
# 🐦 Twitter Sentiment Analysis  

## 📌 Project Overview  
This project analyzes the **sentiment of tweets** in real time using the **Twitter API v2**, **Tweepy**, and **TextBlob**.  
It classifies tweets into **Positive, Negative, or Neutral**, saves results to a CSV file, and generates **visualizations (Pie & Bar charts)** for sentiment distribution.  

This is a beginner-friendly **NLP + Data Analysis** project that demonstrates working with live social media data.  

---

## 🚀 Features  
- ✅ Fetches live tweets using **Twitter/X API v2**  
- ✅ Performs **Sentiment Analysis** with **TextBlob**  
- ✅ Saves tweets with polarity & subjectivity scores into **CSV**  
- ✅ Visualizes results using **Matplotlib** (Pie & Bar charts)  
- ✅ Uses `.env` for secure API key management  

---

## 🛠 Tech Stack  
- **Python 3**  
- **Tweepy** (Twitter API)  
- **TextBlob** (NLP Sentiment Analysis)  
- **Matplotlib** (Data Visualization)  
- **python-dotenv** (Environment variables)  

---

## 📂 Project Structure  
```
twitter_sentiment_analysis/
│── demo.py                # Main script
│── .env                   # Stores API keys (not uploaded to GitHub)
│── tweets_sentiment.csv   # Output CSV file
│── sentiment_pie_chart.png # Pie chart of sentiment distribution
│── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

---

## ⚙️ Setup Instructions  

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/DeepakSaini22/XsentimentalAnalysis.git
cd twitter-sentiment-analysis
```

### 2️⃣ Create Virtual Environment  
```bash
python3 -m venv env
source env/bin/activate   # Mac/Linux
env\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies  
```bash
pip install -r requirements.txt
python3 -m textblob.download_corpora
```

### 4️⃣ Add Your API Keys  
Create a `.env` file in the root folder and add your **Bearer Token**:  
```
BEARER_TOKEN=your_bearer_token_here
```

### 5️⃣ Run the Project  
```bash
python3 demo.py
```

---

## 📊 Example Output  

**CSV File (`tweets_sentiment.csv`)**  

| Tweet                          | Polarity | Subjectivity | Sentiment |
|--------------------------------|----------|--------------|-----------|
| "Trump rally was amazing!"     | 0.80     | 0.75         | Positive  |
| "I dislike the new policy."    | -0.60    | 0.90         | Negative  |
| "Trump spoke at the event."    | 0.00     | 0.10         | Neutral   |

**Visualization**  

Pie Chart:  
![Pie Chart](sentiment_pie_chart.png)  

---

## 📈 Future Improvements  
- 🌐 Deploy as a **Streamlit Dashboard** for real-time analysis  
- 🗂 Expand to **multiple topics** (hashtags, keywords)  
- 📊 Use advanced NLP models (like **VADER** or **Transformers**)  
- ☁️ Deploy on **Heroku / Render / AWS**  

---

## 👨‍💻 Author  
**Deepak Saini**  
📍 B.Tech CSE | Data & AI Enthusiast  
