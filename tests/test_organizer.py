"""
Unit tests for the Tweet Organizer module
Tests the core data structure implementations: Queue, Heap, and Map functionality
"""

import unittest
import sys
import os
from datetime import datetime, timedelta

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.tweet_fetcher import Tweet
from src.organizer import TweetOrganizer, TweetHeapNode


class TestTweetOrganizer(unittest.TestCase):
    """Test cases for the TweetOrganizer class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.organizer = TweetOrganizer()
        self.sample_tweets = self._create_sample_tweets()
        
    def _create_sample_tweets(self):
        """Create sample tweets for testing."""
        base_time = datetime.now()
        tweets = [
            Tweet("001", "Great weather today! ☀️", 100, 20, base_time - timedelta(minutes=5)),
            Tweet("002", "Terrible traffic jam 😡", 15, 3, base_time - timedelta(minutes=10)),
            Tweet("003", "Normal day at work", 8, 1, base_time - timedelta(minutes=15)),
            Tweet("004", "Amazing concert! 🎵", 250, 50, base_time - timedelta(minutes=20)),
            Tweet("005", "Boring meeting", 5, 0, base_time - timedelta(minutes=25)),
        ]
        return tweets
    
    def test_tweet_heap_node_comparison(self):
        """Test TweetHeapNode comparison functionality."""
        tweet1 = self.sample_tweets[0]
        tweet2 = self.sample_tweets[1]
        
        node1 = TweetHeapNode(tweet1, -100)  # Higher priority (negative for max-heap)
        node2 = TweetHeapNode(tweet2, -50)   # Lower priority
        
        # Test comparison operators
        self.assertTrue(node1 < node2)  # node1 should have higher priority
        self.assertFalse(node2 < node1)
        
        node3 = TweetHeapNode(tweet1, -100)  # Same priority as node1
        self.assertTrue(node1 == node3)
    
    def test_add_tweet_basic(self):
        """Test basic tweet addition functionality."""
        tweet = self.sample_tweets[0]
        sentiment_analysis = {'sentiment': 'positive', 'polarity': 0.8}
        
        # Add tweet
        self.organizer.add_tweet(tweet, sentiment_analysis)
        
        # Verify tweet was added
        self.assertEqual(self.organizer.total_tweets, 1)
        self.assertEqual(len(self.organizer.tweet_queue), 1)
        self.assertEqual(len(self.organizer.popularity_heap), 1)
        self.assertEqual(len(self.organizer.sentiment_map['positive']), 1)
    
    def test_add_multiple_tweets(self):
        """Test adding multiple tweets."""
        sentiment_analyses = [
            {'sentiment': 'positive', 'polarity': 0.8},
            {'sentiment': 'negative', 'polarity': -0.6},
            {'sentiment': 'neutral', 'polarity': 0.1},
            {'sentiment': 'positive', 'polarity': 0.9},
            {'sentiment': 'negative', 'polarity': -0.3},
        ]
        
        # Add all sample tweets
        for tweet, analysis in zip(self.sample_tweets, sentiment_analyses):
            self.organizer.add_tweet(tweet, analysis)
        
        # Verify counts
        self.assertEqual(self.organizer.total_tweets, 5)
        self.assertEqual(len(self.organizer.tweet_queue), 5)
        self.assertEqual(len(self.organizer.popularity_heap), 5)
        
        # Check sentiment distribution
        self.assertEqual(len(self.organizer.sentiment_map['positive']), 2)
        self.assertEqual(len(self.organizer.sentiment_map['negative']), 2)
        self.assertEqual(len(self.organizer.sentiment_map['neutral']), 1)
    
    def test_queue_functionality_chronological_order(self):
        """Test queue (deque) maintains chronological order."""
        # Add tweets in order (queue will put most recently added at front)
        for tweet in self.sample_tweets:
            self.organizer.add_tweet(tweet)
        
        latest_tweets = self.organizer.get_latest_tweets(3)
        
        # Should return tweets in order they were added (most recently added first)
        self.assertEqual(len(latest_tweets), 3)
        self.assertEqual(latest_tweets[0].id, "005")  # Last added (most recent in deque)
        self.assertEqual(latest_tweets[1].id, "004")
        self.assertEqual(latest_tweets[2].id, "003")
    
    def test_heap_functionality_popularity_order(self):
        """Test heap maintains popularity-based ordering."""
        # Add tweets with different popularity scores
        for tweet in self.sample_tweets:
            self.organizer.add_tweet(tweet)
        
        popular_tweets = self.organizer.get_most_popular_tweets(3)
        
        # Should return tweets in popularity order (highest first)
        self.assertEqual(len(popular_tweets), 3)
        self.assertEqual(popular_tweets[0].id, "004")  # Most popular (350 score)
        self.assertEqual(popular_tweets[1].id, "001")  # Second (140 score)
        self.assertEqual(popular_tweets[2].id, "002")  # Third (21 score)
        
        # Verify popularity scores are in descending order
        scores = [tweet.popularity_score for tweet in popular_tweets]
        self.assertEqual(scores, sorted(scores, reverse=True))
    
    def test_map_functionality_sentiment_categorization(self):
        """Test map (dictionary) categorizes tweets by sentiment."""
        sentiment_analyses = [
            {'sentiment': 'positive', 'polarity': 0.8},
            {'sentiment': 'negative', 'polarity': -0.6},
            {'sentiment': 'neutral', 'polarity': 0.1},
            {'sentiment': 'positive', 'polarity': 0.5},
            {'sentiment': 'negative', 'polarity': -0.4},
        ]
        
        # Add tweets with sentiment analysis
        for tweet, analysis in zip(self.sample_tweets, sentiment_analyses):
            self.organizer.add_tweet(tweet, analysis)
        
        # Test sentiment-based retrieval
        positive_tweets = self.organizer.get_tweets_by_sentiment('positive')
        negative_tweets = self.organizer.get_tweets_by_sentiment('negative') 
        neutral_tweets = self.organizer.get_tweets_by_sentiment('neutral')
        
        self.assertEqual(len(positive_tweets), 2)
        self.assertEqual(len(negative_tweets), 2)
        self.assertEqual(len(neutral_tweets), 1)
        
        # Verify sentiment data structure
        self.assertEqual(positive_tweets[0]['tweet'].id, "001")
        self.assertEqual(positive_tweets[0]['analysis']['sentiment'], 'positive')
    
    def test_user_mapping(self):
        """Test user-based tweet mapping."""
        # Set specific users for some tweets
        self.sample_tweets[0].user = "user_alice"
        self.sample_tweets[1].user = "user_alice" 
        self.sample_tweets[2].user = "user_bob"
        
        for tweet in self.sample_tweets[:3]:
            self.organizer.add_tweet(tweet)
        
        # Test user-based retrieval
        alice_tweets = self.organizer.get_tweets_by_user("user_alice")
        bob_tweets = self.organizer.get_tweets_by_user("user_bob")
        
        self.assertEqual(len(alice_tweets), 2)
        self.assertEqual(len(bob_tweets), 1)
        
        # Test top users functionality
        top_users = self.organizer.get_top_users_by_activity(5)  # Request more than available
        self.assertEqual(len(top_users), 2)  # Should return actual number of users (alice, bob)
        self.assertEqual(top_users[0][0], "user_alice")  # Most active user
        self.assertEqual(top_users[0][1], 2)  # Tweet count
    
    def test_search_functionality(self):
        """Test tweet search functionality."""
        for tweet in self.sample_tweets:
            self.organizer.add_tweet(tweet)
        
        # Case-insensitive search
        results = self.organizer.search_tweets("weather", case_sensitive=False)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, "001")
        
        # Case-sensitive search
        results = self.organizer.search_tweets("WEATHER", case_sensitive=True)
        self.assertEqual(len(results), 0)  # No uppercase "WEATHER" in tweets
        
        # Search for common word
        results = self.organizer.search_tweets("day")
        self.assertEqual(len(results), 2)  # Should find "today" and "day at work"
    
    def test_statistics_calculation(self):
        """Test statistics calculation functionality."""
        sentiment_analyses = [
            {'sentiment': 'positive', 'polarity': 0.8},
            {'sentiment': 'negative', 'polarity': -0.6},
            {'sentiment': 'neutral', 'polarity': 0.1},
        ]
        
        # Add subset of tweets
        for tweet, analysis in zip(self.sample_tweets[:3], sentiment_analyses):
            self.organizer.add_tweet(tweet, analysis)
        
        stats = self.organizer.get_statistics()
        
        # Verify basic stats
        self.assertEqual(stats['total_tweets'], 3)
        self.assertEqual(stats['total_likes'], 123)  # 100 + 15 + 8
        self.assertEqual(stats['total_retweets'], 24)  # 20 + 3 + 1
        self.assertEqual(stats['unique_users'], 3)
        
        # Verify sentiment distribution
        expected_sentiment = {'positive': 1, 'negative': 1, 'neutral': 1}
        self.assertEqual(stats['sentiment_distribution'], expected_sentiment)
    
    def test_clear_functionality(self):
        """Test clearing all data structures."""
        # Add some tweets
        for tweet in self.sample_tweets[:2]:
            self.organizer.add_tweet(tweet)
        
        # Verify tweets were added
        self.assertEqual(self.organizer.total_tweets, 2)
        
        # Clear all data
        self.organizer.clear_all()
        
        # Verify everything is cleared
        self.assertEqual(self.organizer.total_tweets, 0)
        self.assertEqual(len(self.organizer.tweet_queue), 0)
        self.assertEqual(len(self.organizer.popularity_heap), 0)
        self.assertEqual(len(self.organizer.sentiment_map['positive']), 0)
        self.assertEqual(len(self.organizer.user_map), 0)
    
    def test_edge_cases(self):
        """Test edge cases and error handling."""
        # Test empty organizer operations
        latest = self.organizer.get_latest_tweets(5)
        popular = self.organizer.get_most_popular_tweets(5)
        
        self.assertEqual(len(latest), 0)
        self.assertEqual(len(popular), 0)
        
        # Test getting tweets for non-existent sentiment
        nonexistent = self.organizer.get_tweets_by_sentiment('nonexistent')
        self.assertEqual(len(nonexistent), 0)
        
        # Test getting tweets for non-existent user
        nonexistent_user = self.organizer.get_tweets_by_user('nonexistent_user')
        self.assertEqual(len(nonexistent_user), 0)
    
    def test_tweet_without_sentiment_analysis(self):
        """Test adding tweets without sentiment analysis."""
        tweet = self.sample_tweets[0]
        
        # Add tweet without sentiment analysis
        self.organizer.add_tweet(tweet, None)
        
        # Should still be added to queue and heap
        self.assertEqual(self.organizer.total_tweets, 1)
        self.assertEqual(len(self.organizer.tweet_queue), 1)
        self.assertEqual(len(self.organizer.popularity_heap), 1)
        
        # Should not be added to sentiment map
        total_sentiment_tweets = sum(len(tweets) for tweets in self.organizer.sentiment_map.values())
        self.assertEqual(total_sentiment_tweets, 0)


class TestTweetOrganizerIntegration(unittest.TestCase):
    """Integration tests for TweetOrganizer with other modules."""
    
    def setUp(self):
        """Set up integration test fixtures."""
        self.organizer = TweetOrganizer()
        
    def test_integration_with_tweet_fetcher(self):
        """Test integration with TweetFetcher."""
        try:
            from src.tweet_fetcher import TweetFetcher
            
            fetcher = TweetFetcher()
            tweets = fetcher.fetch_tweets(5)
            
            # Add fetched tweets to organizer
            for tweet in tweets:
                self.organizer.add_tweet(tweet)
            
            self.assertEqual(self.organizer.total_tweets, 5)
            self.assertTrue(len(self.organizer.get_latest_tweets(5)) <= 5)
            
        except ImportError:
            self.skipTest("TweetFetcher not available for integration test")
    
    def test_data_structure_consistency(self):
        """Test that all data structures maintain consistency."""
        # Add multiple tweets
        base_time = datetime.now()
        tweets = [
            Tweet("1", "Test tweet 1", 50, 10, base_time),
            Tweet("2", "Test tweet 2", 100, 20, base_time + timedelta(minutes=1)),
            Tweet("3", "Test tweet 3", 25, 5, base_time + timedelta(minutes=2)),
        ]
        
        analyses = [
            {'sentiment': 'positive', 'polarity': 0.5},
            {'sentiment': 'positive', 'polarity': 0.8},
            {'sentiment': 'neutral', 'polarity': 0.1},
        ]
        
        for tweet, analysis in zip(tweets, analyses):
            self.organizer.add_tweet(tweet, analysis)
        
        # Verify data structure consistency
        self.assertEqual(self.organizer.total_tweets, 3)
        self.assertEqual(len(self.organizer.tweet_queue), 3)
        self.assertEqual(len(self.organizer.popularity_heap), 3)
        
        # Check that the same tweets exist across structures
        queue_ids = {tweet.id for tweet in self.organizer.tweet_queue}
        heap_ids = {node.tweet.id for node in self.organizer.popularity_heap}
        
        expected_ids = {"1", "2", "3"}
        self.assertEqual(queue_ids, expected_ids)
        self.assertEqual(heap_ids, expected_ids)


if __name__ == '__main__':
    # Configure test runner
    unittest.main(verbosity=2, buffer=True)