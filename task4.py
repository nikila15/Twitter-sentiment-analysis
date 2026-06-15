import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("twitter_training.csv", header=None)

# Column names
df.columns = ["ID", "Topic", "Sentiment", "Tweet"]

# Sentiment count
sentiment_counts = df["Sentiment"].value_counts()

print(sentiment_counts)

# Bar chart
plt.figure(figsize=(8,5))
sentiment_counts.plot(kind='bar')
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.show()