"""
Tweet Organizer Module
Implements data structures (Queue, Heap, Map) for organizing tweets by various criteria
"""

import heapq
from collections import deque
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime


class TweetHeapNode:
    """Wrapper class for tweets in heap to handle comparison."""
    
    def __init__(self, tweet, priority: float):
        self.tweet = tweet
        self.priority = priority  # For max-heap, we'll use negative values
        
    def __lt__(self, other):
        return self.priority < other.priority
    
    def __eq__(self, other):
        return self.priority == other.priority
    
    def __repr__(self):
        return f"HeapNode(priority={self.priority}, tweet_id={self.tweet.id})"


class TweetOrganizer:
    """
    Organizes tweets using different data structures:
    - Queue (deque): For chronological ordering (latest tweets)
    - Heap: For priority-based ordering (most popular tweets)  
    - Map (dict): For categorization by sentiment/emotion
    """
    
    def __init__(self):
        # Queue for chronological ordering (latest tweets first)
        self.tweet_queue = deque(maxlen=100)  # Limit size to prevent memory issues
        
        # Max-heap for most popular tweets (using negative values for max-heap behavior)
        self.popularity_heap = []
        
        # Maps for categorization
        self.sentiment_map: Dict[str, List] = {
            'positive': [],
            'negative': [],
            'neutral': []
        }
        
        # Additional maps for organization
        self.user_map: Dict[str, List] = {}  # tweets by user
        self.time_map: Dict[str, List] = {}  # tweets by time period (hour)
        
        # Statistics
        self.total_tweets = 0
        self.stats = {
            'total_likes': 0,
            'total_retweets': 0,
            'avg_popularity': 0.0
        }
    
    def add_tweet(self, tweet, sentiment_analysis: Dict[str, Any] = None):
        """
        Add a tweet to all relevant data structures.
        
        Args:
            tweet: Tweet object to add
            sentiment_analysis: Optional sentiment analysis result
        """
        # Add to queue (latest tweets)
        self.tweet_queue.appendleft(tweet)  # Add to front for latest-first ordering
        
        # Add to heap (most popular tweets) - use negative priority for max-heap
        heap_node = TweetHeapNode(tweet, -tweet.popularity_score)
        heapq.heappush(self.popularity_heap, heap_node)
        
        # Add to sentiment map if analysis provided
        if sentiment_analysis:
            sentiment = sentiment_analysis.get('sentiment', 'neutral')
            self.sentiment_map[sentiment].append({
                'tweet': tweet,
                'analysis': sentiment_analysis
            })
        
        # Add to user map
        if tweet.user not in self.user_map:
            self.user_map[tweet.user] = []
        self.user_map[tweet.user].append(tweet)
        
        # Add to time map (group by hour)
        hour_key = tweet.created_at.strftime('%Y-%m-%d %H:00')
        if hour_key not in self.time_map:
            self.time_map[hour_key] = []
        self.time_map[hour_key].append(tweet)
        
        # Update statistics
        self.total_tweets += 1
        self.stats['total_likes'] += tweet.likes
        self.stats['total_retweets'] += tweet.retweets
        self.stats['avg_popularity'] = (self.stats['total_likes'] + self.stats['total_retweets']) / self.total_tweets
    
    def get_latest_tweets(self, count: int = 5) -> List:
        """Get the most recent tweets from the queue."""
        return list(self.tweet_queue)[:count]
    
    def get_most_popular_tweets(self, count: int = 5) -> List:
        """Get the most popular tweets from the heap."""
        if not self.popularity_heap:
            return []
        
        # Create a copy of the heap to avoid modifying the original
        heap_copy = self.popularity_heap.copy()
        popular_tweets = []
        
        for _ in range(min(count, len(heap_copy))):
            if heap_copy:
                node = heapq.heappop(heap_copy)
                popular_tweets.append(node.tweet)
        
        return popular_tweets
    
    def get_tweets_by_sentiment(self, sentiment: str) -> List[Dict[str, Any]]:
        """Get all tweets with a specific sentiment."""
        return self.sentiment_map.get(sentiment, [])
    
    def get_tweets_by_user(self, user: str) -> List:
        """Get all tweets from a specific user."""
        return self.user_map.get(user, [])
    
    def get_sentiment_distribution(self) -> Dict[str, int]:
        """Get the distribution of tweets by sentiment."""
        return {
            sentiment: len(tweets) 
            for sentiment, tweets in self.sentiment_map.items()
        }
    
    def get_top_users_by_activity(self, count: int = 5) -> List[Tuple[str, int]]:
        """Get users with the most tweets."""
        user_counts = [(user, len(tweets)) for user, tweets in self.user_map.items()]
        user_counts.sort(key=lambda x: x[1], reverse=True)
        return user_counts[:count]
    
    def get_hourly_activity(self) -> Dict[str, int]:
        """Get tweet activity by hour."""
        return {hour: len(tweets) for hour, tweets in self.time_map.items()}
    
    def search_tweets(self, keyword: str, case_sensitive: bool = False) -> List:
        """
        Search for tweets containing a specific keyword.
        
        Args:
            keyword: Keyword to search for
            case_sensitive: Whether search should be case sensitive
            
        Returns:
            List of tweets containing the keyword
        """
        results = []
        search_term = keyword if case_sensitive else keyword.lower()
        
        for tweet in self.tweet_queue:
            text = tweet.text if case_sensitive else tweet.text.lower()
            if search_term in text:
                results.append(tweet)
        
        return results
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics about stored tweets."""
        sentiment_dist = self.get_sentiment_distribution()
        top_users = self.get_top_users_by_activity(3)
        
        return {
            'total_tweets': self.total_tweets,
            'total_likes': self.stats['total_likes'],
            'total_retweets': self.stats['total_retweets'],
            'avg_popularity': round(self.stats['avg_popularity'], 2),
            'sentiment_distribution': sentiment_dist,
            'top_users': top_users,
            'unique_users': len(self.user_map),
            'time_periods': len(self.time_map)
        }
    
    def clear_all(self):
        """Clear all data structures."""
        self.tweet_queue.clear()
        self.popularity_heap.clear()
        self.sentiment_map = {'positive': [], 'negative': [], 'neutral': []}
        self.user_map.clear()
        self.time_map.clear()
        self.total_tweets = 0
        self.stats = {'total_likes': 0, 'total_retweets': 0, 'avg_popularity': 0.0}
    
    def remove_old_tweets(self, hours: int = 24):
        """
        Remove tweets older than specified hours.
        Note: This is a simplified implementation focusing on the queue.
        """
        current_time = datetime.now()
        cutoff_time = current_time.timestamp() - (hours * 3600)
        
        # Filter queue
        old_queue = list(self.tweet_queue)
        self.tweet_queue.clear()
        
        for tweet in old_queue:
            if tweet.created_at.timestamp() > cutoff_time:
                self.tweet_queue.append(tweet)
    
    def get_peak_activity_hours(self) -> List[Tuple[str, int]]:
        """Get hours with peak tweet activity."""
        hourly_activity = self.get_hourly_activity()
        if not hourly_activity:
            return []
        
        sorted_hours = sorted(hourly_activity.items(), key=lambda x: x[1], reverse=True)
        return sorted_hours[:5]  # Top 5 peak hours


if __name__ == "__main__":
    # Test the TweetOrganizer
    from tweet_fetcher import TweetFetcher, Tweet
    from datetime import datetime, timedelta
    
    # Create test tweets
    organizer = TweetOrganizer()
    
    # Create some sample tweets
    tweets = [
        Tweet("1", "Love this sunny day! ☀️", 100, 20, datetime.now() - timedelta(minutes=5)),
        Tweet("2", "Traffic is terrible today 😡", 15, 3, datetime.now() - timedelta(minutes=10)),
        Tweet("3", "Just had lunch. It was okay.", 8, 1, datetime.now() - timedelta(minutes=15)),
        Tweet("4", "Amazing concert last night! 🎵", 250, 50, datetime.now() - timedelta(minutes=20)),
    ]
    
    # Add tweets with mock sentiment analysis
    sentiment_analyses = [
        {'sentiment': 'positive', 'polarity': 0.8},
        {'sentiment': 'negative', 'polarity': -0.6},
        {'sentiment': 'neutral', 'polarity': 0.1},
        {'sentiment': 'positive', 'polarity': 0.9},
    ]
    
    for tweet, analysis in zip(tweets, sentiment_analyses):
        organizer.add_tweet(tweet, analysis)
    
    print("Tweet Organizer Test:")
    print("=" * 30)
    
    print("Latest tweets:")
    for tweet in organizer.get_latest_tweets(3):
        print(f"  - {tweet.text[:40]}... (ID: {tweet.id})")
    
    print("\nMost popular tweets:")
    for tweet in organizer.get_most_popular_tweets(3):
        print(f"  - {tweet.text[:40]}... (Score: {tweet.popularity_score})")
    
    print("\nSentiment distribution:")
    dist = organizer.get_sentiment_distribution()
    for sentiment, count in dist.items():
        print(f"  - {sentiment.capitalize()}: {count}")
    
    print("\nStatistics:")
    stats = organizer.get_statistics()
    for key, value in stats.items():
        if key != 'top_users':
            print(f"  - {key}: {value}")
    
    print("\nPositive tweets:")
    positive_tweets = organizer.get_tweets_by_sentiment('positive')
    for item in positive_tweets:
        tweet = item['tweet']
        analysis = item['analysis']
        print(f"  - {tweet.text[:40]}... (Polarity: {analysis['polarity']})")