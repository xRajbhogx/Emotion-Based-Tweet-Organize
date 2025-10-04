"""
Sentiment Analyzer Module
Uses TextBlob for emotion classification of tweets
"""

from textblob import TextBlob
from typing import Dict, List, Tuple
from enum import Enum
import re


class Sentiment(Enum):
    """Enumeration for sentiment classifications."""
    POSITIVE = "positive"
    NEGATIVE = "negative" 
    NEUTRAL = "neutral"


class SentimentAnalyzer:
    """Analyzes sentiment and emotions in tweet text using TextBlob."""
    
    def __init__(self):
        self.positive_threshold = 0.1
        self.negative_threshold = -0.1
        
    def clean_text(self, text: str) -> str:
        """
        Clean tweet text by removing URLs, mentions, and excess whitespace.
        
        Args:
            text: Raw tweet text
            
        Returns:
            Cleaned text
        """
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        # Remove user mentions and hashtags for cleaner analysis
        text = re.sub(r'@\w+|#\w+', '', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Remove emojis for better TextBlob analysis (optional)
        # text = re.sub(r'[^\w\s]', '', text)
        
        return text.strip()
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """
        Analyze sentiment of text using TextBlob.
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary containing polarity, subjectivity scores and classification
        """
        cleaned_text = self.clean_text(text)
        blob = TextBlob(cleaned_text)
        
        polarity = blob.sentiment.polarity  # Range: -1 (negative) to 1 (positive)
        subjectivity = blob.sentiment.subjectivity  # Range: 0 (objective) to 1 (subjective)
        
        # Classify sentiment based on polarity
        if polarity > self.positive_threshold:
            sentiment = Sentiment.POSITIVE
        elif polarity < self.negative_threshold:
            sentiment = Sentiment.NEGATIVE
        else:
            sentiment = Sentiment.NEUTRAL
            
        return {
            'polarity': polarity,
            'subjectivity': subjectivity,
            'sentiment': sentiment.value,
            'confidence': abs(polarity),  # How confident we are (distance from neutral)
            'cleaned_text': cleaned_text
        }
    
    def get_emotion_intensity(self, polarity: float) -> str:
        """
        Get emotion intensity based on polarity score.
        
        Args:
            polarity: Polarity score from TextBlob
            
        Returns:
            String describing emotion intensity
        """
        abs_polarity = abs(polarity)
        
        if abs_polarity >= 0.7:
            return "very_strong"
        elif abs_polarity >= 0.4:
            return "strong" 
        elif abs_polarity >= 0.2:
            return "moderate"
        elif abs_polarity > 0.05:
            return "weak"
        else:
            return "neutral"
    
    def analyze_batch(self, texts: List[str]) -> List[Dict[str, float]]:
        """
        Analyze sentiment for a batch of texts.
        
        Args:
            texts: List of texts to analyze
            
        Returns:
            List of sentiment analysis results
        """
        return [self.analyze_sentiment(text) for text in texts]
    
    def get_sentiment_summary(self, analyses: List[Dict[str, float]]) -> Dict[str, int]:
        """
        Get summary statistics from a batch of sentiment analyses.
        
        Args:
            analyses: List of sentiment analysis results
            
        Returns:
            Dictionary with counts for each sentiment type
        """
        summary = {
            'positive': 0,
            'negative': 0,
            'neutral': 0,
            'total': len(analyses)
        }
        
        for analysis in analyses:
            sentiment = analysis['sentiment']
            summary[sentiment] += 1
            
        return summary
    
    def find_most_emotional_tweets(self, tweet_analyses: List[Tuple[str, Dict[str, float]]], 
                                 top_n: int = 5) -> List[Tuple[str, Dict[str, float]]]:
        """
        Find the most emotional tweets based on polarity strength.
        
        Args:
            tweet_analyses: List of tuples (tweet_text, analysis_result)
            top_n: Number of top tweets to return
            
        Returns:
            List of most emotional tweets sorted by polarity strength
        """
        # Sort by absolute polarity (emotional intensity)
        sorted_tweets = sorted(
            tweet_analyses, 
            key=lambda x: abs(x[1]['polarity']), 
            reverse=True
        )
        
        return sorted_tweets[:top_n]
    
    def categorize_by_sentiment(self, tweet_analyses: List[Tuple[str, Dict[str, float]]]) -> Dict[str, List[Tuple[str, Dict[str, float]]]]:
        """
        Categorize tweets by their sentiment classification.
        
        Args:
            tweet_analyses: List of tuples (tweet_text, analysis_result)
            
        Returns:
            Dictionary mapping sentiment types to lists of tweets
        """
        categorized = {
            'positive': [],
            'negative': [],
            'neutral': []
        }
        
        for tweet_text, analysis in tweet_analyses:
            sentiment = analysis['sentiment']
            categorized[sentiment].append((tweet_text, analysis))
            
        return categorized


if __name__ == "__main__":
    # Test the SentimentAnalyzer
    analyzer = SentimentAnalyzer()
    
    test_tweets = [
        "I absolutely love this new coffee shop! Best latte ever! ☕️ ❤️",
        "This movie was terrible. Completely wasted my time 👎",
        "The weather today is quite normal, nothing special.",
        "Feeling really frustrated with this traffic jam 😤",
        "Just had the most amazing day at the beach! 🌅"
    ]
    
    print("Sentiment Analysis Results:")
    print("=" * 50)
    
    analyses = []
    for tweet in test_tweets:
        result = analyzer.analyze_sentiment(tweet)
        analyses.append((tweet, result))
        
        print(f"Tweet: {tweet}")
        print(f"Sentiment: {result['sentiment'].upper()}")
        print(f"Polarity: {result['polarity']:.3f}")
        print(f"Subjectivity: {result['subjectivity']:.3f}")
        print(f"Confidence: {result['confidence']:.3f}")
        print(f"Intensity: {analyzer.get_emotion_intensity(result['polarity'])}")
        print("-" * 30)
    
    # Get summary
    summary = analyzer.get_sentiment_summary([analysis[1] for analysis in analyses])
    print(f"\nSentiment Summary:")
    for sentiment, count in summary.items():
        print(f"  {sentiment.capitalize()}: {count}")
        
    # Find most emotional tweets
    most_emotional = analyzer.find_most_emotional_tweets(analyses, top_n=2)
    print(f"\nMost Emotional Tweets:")
    for i, (tweet, analysis) in enumerate(most_emotional, 1):
        print(f"  {i}. {tweet[:50]}... (Polarity: {analysis['polarity']:.3f})")