import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import numpy as np

nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

def preprocess_text(text):
    """
    Tokenizes, removes stopwords, and lowercases the input text.
    """
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text)
    filtered_sentence = [w.lower() for w in word_tokens if not w.lower() in stop_words and w.isalnum()]
    return " ".join(filtered_sentence)

def cluster_news(articles, num_clusters=3):
    """
    Clusters news articles based on semantic similarity using TF-IDF and K-Means.
    """
    preprocessed_articles = [preprocess_text(article) for article in articles]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(preprocessed_articles)

    kmeans = KMeans(n_clusters=num_clusters, random_state=0, n_init=10)
    kmeans.fit(tfidf_matrix)

    clusters = [[] for _ in range(num_clusters)]
    for i, label in enumerate(kmeans.labels_):
        clusters[label].append(articles[i])

    return clusters

if __name__ == "__main__":
    # Synthetic news articles
    news_articles = [
        "Apple is expected to announce a new iPhone next month.",
        "The stock market experienced a significant drop today.",
        "New research suggests that coffee may have health benefits.",
        "Google released a new version of its Android operating system.",
        "The government is considering new regulations for the tech industry.",
        "A major earthquake struck Japan, causing widespread damage.",
        "Scientists have discovered a new species of bird in the Amazon rainforest.",
        "The central bank raised interest rates to combat inflation.",
        "Tesla announced record sales for its electric vehicles.",
        "A new study shows the impact of climate change on coastal communities."
    ]

    # Cluster the news articles
    clusters = cluster_news(news_articles, num_clusters=3)

    # Print the clusters
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}:")
        for article in cluster:
            print(f"- {article}")
        print("\n")