#!/usr/bin/env python3
"""
Main Entry Point for Emotion-Based Tweet Organizer
Demonstrates the complete workflow: fetch tweets → analyze sentiment → organize data → display results
"""

import sys
import os
from datetime import datetime

# Add src directory to Python path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.tweet_fetcher import TweetFetcher, Tweet
from src.sentiment_analyzer import SentimentAnalyzer
from src.organizer import TweetOrganizer

# Try to import visualizer, but continue without it if matplotlib is not available
try:
    from src.visualizer import TweetVisualizer
    VISUALIZATION_AVAILABLE = True
except ImportError:
    print("⚠️  Matplotlib not available. Visualizations will be skipped.")
    TweetVisualizer = None
    VISUALIZATION_AVAILABLE = False


def print_separator(title: str = "", width: int = 60):
    """Print a formatted separator line."""
    if title:
        print(f"\n{'='*width}")
        print(f" {title.center(width-2)} ")
        print(f"{'='*width}")
    else:
        print(f"{'='*width}")


def display_tweet_info(tweet, analysis=None, index=None):
    """Display formatted information about a tweet."""
    prefix = f"{index}. " if index is not None else "• "
    print(f"{prefix}Tweet ID: {tweet.id}")
    print(f"   Text: {tweet.text}")
    print(f"   User: {tweet.user}")
    print(f"   Engagement: {tweet.likes} likes, {tweet.retweets} retweets")
    print(f"   Popularity Score: {tweet.popularity_score}")
    print(f"   Created: {tweet.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    if analysis:
        print(f"   Sentiment: {analysis['sentiment'].upper()} (Polarity: {analysis['polarity']:.3f})")
        print(f"   Confidence: {analysis['confidence']:.3f}")
    
    print()


def display_menu():
    """Display the interactive menu options."""
    print("\n" + "="*60)
    print("🐦 EMOTION-BASED TWEET ORGANIZER - INTERACTIVE MENU")
    print("="*60)
    print("1. 📥 Fetch and Analyze Tweets")
    print("2. 🕐 View Latest Tweets (Queue)")
    print("3. 🔥 View Most Popular Tweets (Heap)")
    print("4. 😊 View Tweets by Sentiment (Map)")
    print("5. 📈 View Statistics")
    print("6. 🌟 Find Most Emotional Tweets")
    print("7. 🔍 Search Tweets by Keyword")
    print("8. 📊 Generate Visualizations")
    print("9. 🗑️  Clear All Data")
    print("0. 🚪 Exit")
    print("="*60)


def get_tweet_count():
    """Get the number of tweets from user input."""
    while True:
        try:
            count = int(input("📊 How many tweets would you like to process? (1-50): "))
            if 1 <= count <= 50:
                return count
            else:
                print("❌ Please enter a number between 1 and 50.")
        except ValueError:
            print("❌ Please enter a valid number.")


def get_display_count(max_available):
    """Get the number of items to display from user input."""
    while True:
        try:
            count = int(input(f"📋 How many items to display? (1-{max_available}): "))
            if 1 <= count <= max_available:
                return count
            else:
                print(f"❌ Please enter a number between 1 and {max_available}.")
        except ValueError:
            print("❌ Please enter a valid number.")


def main():
    """Main execution function with interactive menu."""
    print_separator("🐦 EMOTION-BASED TWEET ORGANIZER 🐦")
    print("Interactive Data Structures Demo: Queue, Heap, and Map for Tweet Organization")
    print("Using TextBlob for sentiment analysis and matplotlib for visualization\n")
    
    # Initialize components
    print("🔧 Initializing components...")
    tweet_fetcher = TweetFetcher(use_mock_data=True)
    sentiment_analyzer = SentimentAnalyzer()
    tweet_organizer = TweetOrganizer()
    
    if VISUALIZATION_AVAILABLE:
        visualizer = TweetVisualizer()
        print("✅ All components (including visualizer) initialized successfully!")
    else:
        visualizer = None
        print("✅ Core components initialized successfully! (Visualizer skipped)")
    
    # Store processed tweets for reference
    processed_tweets = []
    tweet_analyses = []
    
    # Interactive menu loop
    try:
        while True:
            display_menu()
            choice = input("🎯 Enter your choice (0-9): ").strip()
            
            if choice == '0':
                print("\n👋 Thank you for using the Emotion-Based Tweet Organizer!")
                print("🚀 Happy coding!")
                break
                
            elif choice == '1':
                print_separator("📥 FETCHING AND ANALYZING TWEETS")
                
                # Get user input for number of tweets
                tweet_count = get_tweet_count()
                
                print(f"📥 Fetching {tweet_count} mock tweets...")
                tweets = tweet_fetcher.fetch_tweets(tweet_count)
                processed_tweets = tweets
                print(f"✅ Successfully fetched {len(tweets)} tweets\n")
                
                # Display sample tweets
                if tweets:
                    sample_count = min(3, len(tweets))
                    print(f"Sample of fetched tweets (showing {sample_count}):")
                    for i, tweet in enumerate(tweets[:sample_count], 1):
                        display_tweet_info(tweet, index=i)
                
                # Analyze sentiment
                print("🧠 Analyzing sentiment for all tweets...")
                tweet_analyses = []
                for tweet in tweets:
                    analysis = sentiment_analyzer.analyze_sentiment(tweet.text)
                    tweet_analyses.append((tweet, analysis))
                
                print(f"✅ Sentiment analysis completed for {len(tweets)} tweets")
                
                # Organize tweets using data structures
                print("🗂️  Organizing tweets using data structures...")
                tweet_organizer.clear_all()  # Clear previous data
                
                for tweet, analysis in tweet_analyses:
                    tweet_organizer.add_tweet(tweet, analysis)
                
                print(f"✅ Successfully organized {tweet_organizer.total_tweets} tweets")
                print("   📊 Data structures populated:")
                print("      • Queue: Latest tweets (chronological)")
                print("      • Heap: Most popular tweets (by engagement)")
                print("      • Map: Tweets categorized by sentiment")
                
            elif choice == '2':
                print_separator("🕐 LATEST TWEETS (Queue - deque)")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                else:
                    max_tweets = min(tweet_organizer.total_tweets, 10)
                    display_count = get_display_count(max_tweets)
                    
                    latest_tweets = tweet_organizer.get_latest_tweets(display_count)
                    print(f"\n📋 Showing {len(latest_tweets)} most recent tweets:")
                    for i, tweet in enumerate(latest_tweets, 1):
                        display_tweet_info(tweet, index=i)
                
            elif choice == '3':
                print_separator("🔥 MOST POPULAR TWEETS (Heap - heapq)")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                else:
                    max_tweets = min(tweet_organizer.total_tweets, 10)
                    display_count = get_display_count(max_tweets)
                    
                    popular_tweets = tweet_organizer.get_most_popular_tweets(display_count)
                    print(f"\n📋 Showing {len(popular_tweets)} most popular tweets:")
                    for i, tweet in enumerate(popular_tweets, 1):
                        display_tweet_info(tweet, index=i)
                
            elif choice == '4':
                print_separator("😊 TWEETS BY SENTIMENT (Map - dictionary)")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                else:
                    sentiment_distribution = tweet_organizer.get_sentiment_distribution()
                    
                    print("\n📊 Sentiment Distribution:")
                    for sentiment, count in sentiment_distribution.items():
                        print(f"   {sentiment.capitalize()}: {count} tweets")
                    
                    print("\n📋 Select sentiment to view:")
                    print("1. Positive tweets")
                    print("2. Negative tweets") 
                    print("3. Neutral tweets")
                    print("4. All sentiments")
                    
                    sentiment_choice = input("Choose (1-4): ").strip()
                    sentiment_map = {'1': 'positive', '2': 'negative', '3': 'neutral'}
                    
                    if sentiment_choice in sentiment_map:
                        sentiment = sentiment_map[sentiment_choice]
                        tweets_data = tweet_organizer.get_tweets_by_sentiment(sentiment)
                        
                        if tweets_data:
                            max_display = min(len(tweets_data), 5)
                            display_count = get_display_count(max_display)
                            
                            print(f"\n📋 {sentiment.upper()} TWEETS ({len(tweets_data)} total):")
                            for i, item in enumerate(tweets_data[:display_count], 1):
                                tweet = item['tweet']
                                analysis = item['analysis']
                                display_tweet_info(tweet, analysis, index=i)
                        else:
                            print(f"❌ No {sentiment} tweets found.")
                    
                    elif sentiment_choice == '4':
                        for sentiment, count in sentiment_distribution.items():
                            tweets_data = tweet_organizer.get_tweets_by_sentiment(sentiment)
                            print(f"\n📋 {sentiment.upper()} TWEETS ({count} total):")
                            
                            for i, item in enumerate(tweets_data[:2], 1):  # Show top 2 per category
                                tweet = item['tweet']
                                analysis = item['analysis']
                                display_tweet_info(tweet, analysis, index=i)
                    else:
                        print("❌ Invalid choice.")
                
            elif choice == '5':
                print_separator("📈 COMPREHENSIVE STATISTICS")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                else:
                    stats = tweet_organizer.get_statistics()
                    
                    print("📈 OVERALL STATISTICS:")
                    print(f"   Total Tweets Processed: {stats['total_tweets']}")
                    print(f"   Total Likes: {stats['total_likes']:,}")
                    print(f"   Total Retweets: {stats['total_retweets']:,}")
                    print(f"   Average Popularity Score: {stats['avg_popularity']:.1f}")
                    print(f"   Unique Users: {stats['unique_users']}")
                    print(f"   Time Periods Covered: {stats['time_periods']}")
                    
                    print(f"\n📊 SENTIMENT BREAKDOWN:")
                    for sentiment, count in stats['sentiment_distribution'].items():
                        percentage = (count / stats['total_tweets']) * 100 if stats['total_tweets'] > 0 else 0
                        print(f"   {sentiment.capitalize()}: {count} tweets ({percentage:.1f}%)")
                    
                    print(f"\n👥 TOP ACTIVE USERS:")
                    for i, (user, tweet_count) in enumerate(stats['top_users'][:5], 1):
                        print(f"   {i}. {user}: {tweet_count} tweets")
                
            elif choice == '6':
                print_separator("🌟 MOST EMOTIONAL TWEETS")
                if not tweet_analyses:
                    print("❌ No analyzed tweets available. Please fetch tweets first (option 1).")
                else:
                    max_tweets = min(len(tweet_analyses), 10)
                    display_count = get_display_count(max_tweets)
                    
                    tweet_text_analyses = [(tweet.text, analysis) for tweet, analysis in tweet_analyses]
                    most_emotional = sentiment_analyzer.find_most_emotional_tweets(tweet_text_analyses, top_n=display_count)
                    
                    print(f"\n📋 {len(most_emotional)} Most Emotional Tweets (by polarity strength):")
                    for i, (text, analysis) in enumerate(most_emotional, 1):
                        print(f"{i}. \"{text[:70]}{'...' if len(text) > 70 else ''}\"")
                        print(f"   Sentiment: {analysis['sentiment'].upper()} | Polarity: {analysis['polarity']:.3f}")
                        print(f"   Confidence: {analysis['confidence']:.3f}")
                        print()
                
            elif choice == '7':
                print_separator("🔍 SEARCH TWEETS BY KEYWORD")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                else:
                    keyword = input("🔎 Enter keyword to search: ").strip()
                    if keyword:
                        search_results = tweet_organizer.search_tweets(keyword)
                        print(f"\n📋 Found {len(search_results)} tweets containing '{keyword}':")
                        
                        if search_results:
                            max_display = min(len(search_results), 5)
                            display_count = get_display_count(max_display)
                            
                            for i, tweet in enumerate(search_results[:display_count], 1):
                                display_tweet_info(tweet, index=i)
                        else:
                            print("❌ No tweets found with that keyword.")
                    else:
                        print("❌ Please enter a valid keyword.")
                
            elif choice == '8':
                print_separator("📊 GENERATE VISUALIZATIONS")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No tweets available. Please fetch tweets first (option 1).")
                elif not VISUALIZATION_AVAILABLE:
                    print("⚠️  Matplotlib not available - visualizations skipped")
                    print("   💡 To enable visualizations, install matplotlib:")
                    print("      pip install matplotlib")
                else:
                    try:
                        sentiment_distribution = tweet_organizer.get_sentiment_distribution()
                        
                        print("📊 Generating visualizations...")
                        print("   Creating sentiment distribution pie chart...")
                        visualizer.plot_sentiment_distribution(
                            sentiment_distribution, 
                            save_path="sentiment_distribution.png",
                            show_plot=False
                        )
                        print("   ✅ Sentiment chart saved as 'sentiment_distribution.png'")
                        
                        print("   Creating popularity bar chart...")
                        visualizer.plot_top_tweets_popularity(
                            processed_tweets,
                            save_path="top_tweets_popularity.png", 
                            show_plot=False
                        )
                        print("   ✅ Popularity chart saved as 'top_tweets_popularity.png'")
                        
                        print("   Creating engagement scatter plot...")
                        visualizer.plot_engagement_analysis(
                            processed_tweets,
                            save_path="engagement_analysis.png",
                            show_plot=False
                        )
                        print("   ✅ Engagement chart saved as 'engagement_analysis.png'")
                        
                        print("   Creating comprehensive dashboard...")
                        visualizer.create_dashboard(
                            tweet_organizer,
                            processed_tweets,
                            save_path="tweet_dashboard.png",
                            show_plot=False
                        )
                        print("   ✅ Dashboard saved as 'tweet_dashboard.png'")
                        print("\n🎨 All visualizations generated successfully!")
                        
                    except Exception as e:
                        print(f"   ⚠️  Visualization error: {e}")
                        print("   💡 Check matplotlib installation and dependencies")
                
            elif choice == '9':
                print_separator("🗑️  CLEAR ALL DATA")
                if tweet_organizer.total_tweets == 0:
                    print("❌ No data to clear.")
                else:
                    confirm = input(f"⚠️  Are you sure you want to clear all {tweet_organizer.total_tweets} tweets? (y/N): ").strip().lower()
                    if confirm == 'y':
                        tweet_organizer.clear_all()
                        processed_tweets.clear()
                        tweet_analyses.clear()
                        print("✅ All data cleared successfully!")
                    else:
                        print("❌ Clear operation cancelled.")
            
            else:
                print("❌ Invalid choice. Please select a number from 0-9.")
                
            # Pause before showing menu again (except for exit)
            if choice != '0':
                input("\n⏸️  Press Enter to continue...")
                
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye! Thanks for using the Emotion-Based Tweet Organizer!")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        print(f"🐛 Check that all dependencies are installed:")
        print(f"   pip install -r requirements.txt")
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)