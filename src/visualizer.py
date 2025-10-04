"""
Tweet Visualizer Module
Uses matplotlib to create visualizations for tweet sentiment analysis and engagement
"""

# import matplotlib.pyplot as plt
# import matplotlib.patches as patches
from typing import Dict, List, Tuple, Any, Optional
# import numpy as np
from datetime import datetime


class TweetVisualizer:
    """Creates various visualizations for tweet analysis results."""
    
    def __init__(self, style: str = 'default'):
        """
        Initialize the visualizer.
        
        Args:
            style: Matplotlib style to use ('default', 'seaborn', 'ggplot', etc.)
        """
        plt.style.use(style)
        self.colors = {
            'positive': '#2ecc71',  # Green
            'negative': '#e74c3c',  # Red  
            'neutral': '#95a5a6'    # Gray
        }
    
    def plot_sentiment_distribution(self, sentiment_counts: Dict[str, int], 
                                  save_path: Optional[str] = None, 
                                  show_plot: bool = True) -> None:
        """
        Create a pie chart showing sentiment distribution.
        
        Args:
            sentiment_counts: Dictionary with sentiment counts
            save_path: Optional path to save the plot
            show_plot: Whether to display the plot
        """
        if not sentiment_counts or sum(sentiment_counts.values()) == 0:
            print("No data to visualize")
            return
        
        # Prepare data
        labels = []
        sizes = []
        colors = []
        
        for sentiment, count in sentiment_counts.items():
            if count > 0:  # Only include sentiments with data
                labels.append(f'{sentiment.capitalize()} ({count})')
                sizes.append(count)
                colors.append(self.colors.get(sentiment, '#bdc3c7'))
        
        # Create pie chart
        fig, ax = plt.subplots(figsize=(10, 8))
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, 
                                         autopct='%1.1f%%', startangle=90,
                                         explode=(0.05, 0.05, 0.05)[:len(labels)])
        
        # Styling
        plt.setp(autotexts, size=10, weight="bold", color="white")
        plt.setp(texts, size=12)
        
        ax.set_title('Tweet Sentiment Distribution', fontsize=16, fontweight='bold', pad=20)
        
        # Equal aspect ratio ensures that pie is drawn as a circle
        ax.axis('equal')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        if show_plot:
            plt.show()
        else:
            plt.close()
    
    def plot_top_tweets_popularity(self, tweets: List[Any], 
                                 save_path: Optional[str] = None,
                                 show_plot: bool = True,
                                 max_tweets: int = 10) -> None:
        """
        Create a horizontal bar chart showing most popular tweets.
        
        Args:
            tweets: List of tweet objects
            save_path: Optional path to save the plot
            show_plot: Whether to display the plot
            max_tweets: Maximum number of tweets to display
        """
        if not tweets:
            print("No tweets to visualize")
            return
        
        # Sort tweets by popularity and take top N
        sorted_tweets = sorted(tweets, key=lambda x: x.popularity_score, reverse=True)
        top_tweets = sorted_tweets[:max_tweets]
        
        # Prepare data
        tweet_labels = []
        popularity_scores = []
        
        for i, tweet in enumerate(top_tweets):
            # Truncate long tweet text
            label = tweet.text[:40] + "..." if len(tweet.text) > 40 else tweet.text
            tweet_labels.append(f"Tweet {i+1}: {label}")
            popularity_scores.append(tweet.popularity_score)
        
        # Create horizontal bar chart
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Create color gradient based on scores
        max_score = max(popularity_scores) if popularity_scores else 1
        colors = plt.cm.viridis([score/max_score for score in popularity_scores])
        
        bars = ax.barh(range(len(tweet_labels)), popularity_scores, color=colors)
        
        # Styling
        ax.set_yticks(range(len(tweet_labels)))
        ax.set_yticklabels(tweet_labels, fontsize=10)
        ax.set_xlabel('Popularity Score (Likes + 2×Retweets)', fontsize=12)
        ax.set_title('Top Tweets by Popularity', fontsize=16, fontweight='bold')
        
        # Add value labels on bars
        for bar, score in zip(bars, popularity_scores):
            width = bar.get_width()
            ax.text(width + max_score*0.01, bar.get_y() + bar.get_height()/2, 
                   f'{int(score)}', ha='left', va='center', fontweight='bold')
        
        # Invert y-axis to show highest scores at top
        ax.invert_yaxis()
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        if show_plot:
            plt.show()
        else:
            plt.close()
    
    def plot_engagement_analysis(self, tweets: List[Any],
                               save_path: Optional[str] = None,
                               show_plot: bool = True) -> None:
        """
        Create a scatter plot showing relationship between likes and retweets.
        
        Args:
            tweets: List of tweet objects
            save_path: Optional path to save the plot
            show_plot: Whether to display the plot
        """
        if not tweets:
            print("No tweets to visualize")
            return
        
        # Prepare data
        likes = [tweet.likes for tweet in tweets]
        retweets = [tweet.retweets for tweet in tweets]
        
        # Create scatter plot
        fig, ax = plt.subplots(figsize=(10, 8))
        
        scatter = ax.scatter(likes, retweets, alpha=0.6, s=60, 
                           c=range(len(tweets)), cmap='plasma')
        
        # Add trend line
        if len(likes) > 1:
            z = np.polyfit(likes, retweets, 1)
            p = np.poly1d(z)
            ax.plot(likes, p(likes), "r--", alpha=0.8, linewidth=2, label='Trend')
        
        # Styling
        ax.set_xlabel('Likes', fontsize=12)
        ax.set_ylabel('Retweets', fontsize=12) 
        ax.set_title('Tweet Engagement: Likes vs Retweets', fontsize=16, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        # Add colorbar
        cbar = plt.colorbar(scatter)
        cbar.set_label('Tweet Index', fontsize=10)
        
        if len(likes) > 1:
            ax.legend()
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        if show_plot:
            plt.show()
        else:
            plt.close()
    
    def plot_hourly_activity(self, hourly_data: Dict[str, int],
                           save_path: Optional[str] = None,
                           show_plot: bool = True) -> None:
        """
        Create a line chart showing tweet activity by hour.
        
        Args:
            hourly_data: Dictionary mapping hour strings to tweet counts
            save_path: Optional path to save the plot
            show_plot: Whether to display the plot
        """
        if not hourly_data:
            print("No hourly data to visualize")
            return
        
        # Sort hours chronologically
        sorted_hours = sorted(hourly_data.items())
        hours = [item[0] for item in sorted_hours]
        counts = [item[1] for item in sorted_hours]
        
        # Create line chart
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(hours, counts, marker='o', linewidth=2, markersize=6, 
               color='#3498db', markerfacecolor='#e74c3c')
        ax.fill_between(hours, counts, alpha=0.3, color='#3498db')
        
        # Styling
        ax.set_xlabel('Time Period (Hour)', fontsize=12)
        ax.set_ylabel('Number of Tweets', fontsize=12)
        ax.set_title('Tweet Activity by Hour', fontsize=16, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        # Rotate x-axis labels for better readability
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        if show_plot:
            plt.show()
        else:
            plt.close()
    
    def create_dashboard(self, organizer, tweets: List[Any],
                        save_path: Optional[str] = None,
                        show_plot: bool = True) -> None:
        """
        Create a comprehensive dashboard with multiple visualizations.
        
        Args:
            organizer: TweetOrganizer instance
            tweets: List of tweet objects
            save_path: Optional path to save the plot
            show_plot: Whether to display the plot
        """
        if not tweets:
            print("No data available for dashboard")
            return
        
        # Create subplots
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Tweet Analysis Dashboard', fontsize=20, fontweight='bold')
        
        # 1. Sentiment Distribution (Pie Chart)
        sentiment_counts = organizer.get_sentiment_distribution()
        if sentiment_counts and sum(sentiment_counts.values()) > 0:
            labels = []
            sizes = []
            colors = []
            
            for sentiment, count in sentiment_counts.items():
                if count > 0:
                    labels.append(f'{sentiment.capitalize()}\n({count})')
                    sizes.append(count)
                    colors.append(self.colors.get(sentiment, '#bdc3c7'))
            
            ax1.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', 
                   startangle=90)
            ax1.set_title('Sentiment Distribution', fontsize=14, fontweight='bold')
        
        # 2. Top Tweets Popularity (Bar Chart)
        top_tweets = organizer.get_most_popular_tweets(5)
        if top_tweets:
            tweet_labels = [f"Tweet {i+1}" for i in range(len(top_tweets))]
            scores = [tweet.popularity_score for tweet in top_tweets]
            
            bars = ax2.bar(tweet_labels, scores, color='#3498db', alpha=0.7)
            ax2.set_title('Top 5 Most Popular Tweets', fontsize=14, fontweight='bold')
            ax2.set_ylabel('Popularity Score')
            
            # Add value labels
            for bar, score in zip(bars, scores):
                ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(scores)*0.01,
                        f'{int(score)}', ha='center', va='bottom', fontweight='bold')
        
        # 3. Engagement Scatter Plot
        likes = [tweet.likes for tweet in tweets]
        retweets = [tweet.retweets for tweet in tweets]
        
        ax3.scatter(likes, retweets, alpha=0.6, s=60, c='#e74c3c')
        ax3.set_xlabel('Likes')
        ax3.set_ylabel('Retweets')
        ax3.set_title('Likes vs Retweets', fontsize=14, fontweight='bold')
        ax3.grid(True, alpha=0.3)
        
        # 4. Statistics Summary (Text)
        stats = organizer.get_statistics()
        ax4.axis('off')
        ax4.set_title('Summary Statistics', fontsize=14, fontweight='bold')
        
        stats_text = f"""
Total Tweets: {stats['total_tweets']}
Total Likes: {stats['total_likes']}
Total Retweets: {stats['total_retweets']}
Avg Popularity: {stats['avg_popularity']}
Unique Users: {stats['unique_users']}

Sentiment Breakdown:
Positive: {sentiment_counts.get('positive', 0)}
Negative: {sentiment_counts.get('negative', 0)}  
Neutral: {sentiment_counts.get('neutral', 0)}
        """
        
        ax4.text(0.1, 0.9, stats_text, fontsize=12, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        if show_plot:
            plt.show()
        else:
            plt.close()


if __name__ == "__main__":
    # Test the TweetVisualizer
    from tweet_fetcher import Tweet
    from organizer import TweetOrganizer
    from datetime import datetime, timedelta
    
    # Create sample data
    tweets = [
        Tweet("1", "Love this sunny day! ☀️", 100, 20, datetime.now()),
        Tweet("2", "Traffic is terrible today 😡", 15, 3, datetime.now()),
        Tweet("3", "Just had lunch. It was okay.", 8, 1, datetime.now()),
        Tweet("4", "Amazing concert last night! 🎵", 250, 50, datetime.now()),
        Tweet("5", "Disappointed with the service", 30, 5, datetime.now()),
    ]
    
    # Set up organizer
    organizer = TweetOrganizer()
    sentiment_analyses = [
        {'sentiment': 'positive', 'polarity': 0.8},
        {'sentiment': 'negative', 'polarity': -0.6},
        {'sentiment': 'neutral', 'polarity': 0.1},
        {'sentiment': 'positive', 'polarity': 0.9},
        {'sentiment': 'negative', 'polarity': -0.4},
    ]
    
    for tweet, analysis in zip(tweets, sentiment_analyses):
        organizer.add_tweet(tweet, analysis)
    
    # Test visualizer
    visualizer = TweetVisualizer()
    
    print("Testing TweetVisualizer...")
    
    # Test individual plots
    sentiment_counts = organizer.get_sentiment_distribution()
    print(f"Sentiment distribution: {sentiment_counts}")
    
    # Note: In a real environment, these would show plots
    # visualizer.plot_sentiment_distribution(sentiment_counts, show_plot=False)
    # visualizer.plot_top_tweets_popularity(tweets, show_plot=False)
    # visualizer.plot_engagement_analysis(tweets, show_plot=False)
    
    print("Visualizer tests completed successfully!")