"""
Tweet Fetcher Module
Handles getting tweets with mock/sample data functionality
"""

import random
from datetime import datetime, timedelta
from typing import List, Dict, Any


class Tweet:
    """Represents a tweet with its metadata."""
    
    def __init__(self, id: str, text: str, likes: int, retweets: int, 
                 created_at: datetime = None, user: str = None):
        self.id = id
        self.text = text
        self.likes = likes
        self.retweets = retweets
        self.created_at = created_at or datetime.now()
        self.user = user or f"user_{random.randint(1000, 9999)}"
        self.popularity_score = likes + (retweets * 2)  # Weighted popularity
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert tweet to dictionary representation."""
        return {
            'id': self.id,
            'text': self.text,
            'likes': self.likes,
            'retweets': self.retweets,
            'created_at': self.created_at.isoformat(),
            'user': self.user,
            'popularity_score': self.popularity_score
        }
    
    def __repr__(self):
        return f"Tweet(id='{self.id}', text='{self.text[:30]}...', likes={self.likes}, retweets={self.retweets})"


class TweetFetcher:
    """Fetches tweets using mock data or real Twitter API."""
    
    def __init__(self, use_mock_data: bool = True):
        self.use_mock_data = use_mock_data
        self.mock_tweets = self._generate_mock_tweets()
    
    def _generate_mock_tweets(self) -> List[Tweet]:
        """Generate sample tweets with diverse sentiments and engagement."""
        sample_tweets = [
            {
                'text': "Just had the most amazing day at the beach! The sunset was absolutely breathtaking 🌅",
                'likes': 145,
                'retweets': 23
            },
            {
                'text': "Feeling really frustrated with this traffic jam. Been stuck here for an hour 😤",
                'likes': 12,
                'retweets': 3
            },
            {
                'text': "The weather today is quite normal, nothing special to report.",
                'likes': 8,
                'retweets': 1
            },
            {
                'text': "I absolutely love this new coffee shop! Best latte I've ever had ☕️ ❤️",
                'likes': 89,
                'retweets': 15
            },
            {
                'text': "This movie was terrible. Completely wasted my time and money 👎",
                'likes': 34,
                'retweets': 7
            },
            {
                'text': "Just finished reading a book. It was okay, nothing extraordinary.",
                'likes': 6,
                'retweets': 0
            },
            {
                'text': "Congratulations to the team! We did it! So proud of everyone's hard work 🎉",
                'likes': 203,
                'retweets': 45
            },
            {
                'text': "Really disappointed with the service at this restaurant. Very rude staff 😞",
                'likes': 28,
                'retweets': 5
            },
            {
                'text': "Meeting went as expected. Nothing too exciting, just regular business discussions.",
                'likes': 4,
                'retweets': 1
            },
            {
                'text': "This new album is INCREDIBLE! Every song is a masterpiece 🎵 Can't stop listening!",
                'likes': 167,
                'retweets': 32
            }
        ]
        
        tweets = []
        base_time = datetime.now() - timedelta(hours=24)
        
        for i, tweet_data in enumerate(sample_tweets):
            tweet = Tweet(
                id=f"tweet_{i+1:03d}",
                text=tweet_data['text'],
                likes=tweet_data['likes'],
                retweets=tweet_data['retweets'],
                created_at=base_time + timedelta(minutes=random.randint(0, 1440)),  # Random time in last 24h
                user=f"user_{random.randint(1000, 9999)}"
            )
            tweets.append(tweet)
        
        return tweets
    
    def fetch_tweets(self, count: int = 10) -> List[Tweet]:
        """
        Fetch tweets (mock or real).
        
        Args:
            count: Number of tweets to fetch
            
        Returns:
            List of Tweet objects
        """
        if self.use_mock_data:
            return self.mock_tweets[:count]
        else:
            # In a real implementation, this would use the Twitter API
            # For now, we'll return mock data with a warning
            print("Warning: Real Twitter API not implemented. Using mock data.")
            return self.mock_tweets[:count]
    
    def fetch_by_keyword(self, keyword: str, count: int = 5) -> List[Tweet]:
        """
        Fetch tweets containing a specific keyword.
        
        Args:
            keyword: Keyword to search for
            count: Number of tweets to return
            
        Returns:
            List of Tweet objects containing the keyword
        """
        matching_tweets = [
            tweet for tweet in self.mock_tweets 
            if keyword.lower() in tweet.text.lower()
        ]
        return matching_tweets[:count]
    
    def get_latest_tweets(self, count: int = 5) -> List[Tweet]:
        """Get the most recent tweets."""
        sorted_tweets = sorted(self.mock_tweets, key=lambda x: x.created_at, reverse=True)
        return sorted_tweets[:count]
    
    def get_most_popular_tweets(self, count: int = 5) -> List[Tweet]:
        """Get the most popular tweets by engagement."""
        sorted_tweets = sorted(self.mock_tweets, key=lambda x: x.popularity_score, reverse=True)
        return sorted_tweets[:count]


if __name__ == "__main__":
    # Test the TweetFetcher
    fetcher = TweetFetcher()
    
    print("Sample tweets:")
    tweets = fetcher.fetch_tweets(5)
    for tweet in tweets:
        print(f"  {tweet}")
    
    print(f"\nMost popular tweets:")
    popular = fetcher.get_most_popular_tweets(3)
    for tweet in popular:
        print(f"  {tweet} (Score: {tweet.popularity_score})")