# 🐦 Emotion-Based Tweet Organizer

A comprehensive Python project that demonstrates data structures (Queue, Heap, Map) implementation for organizing and analyzing tweets based on emotions and sentiment analysis.

## 📋 Project Overview

This project showcases practical implementation of fundamental data structures in a real-world scenario:
- **Queue (deque)**: Manages chronological tweet ordering
- **Heap (heapq)**: Prioritizes tweets by popularity/engagement
- **Map (dictionary)**: Categories tweets by sentiment and other attributes

The system fetches tweets, analyzes their sentiment using TextBlob, organizes them using various data structures, and provides comprehensive analysis with optional visualizations.

## 🏗️ Project Structure

```
emotion_tweet_organizer/
│── venv/                    # Virtual environment
│── main.py                  # Entry point - runs complete demo
│── requirements.txt         # Python dependencies
│── README.md               # This file
│
├── src/                    # Source code modules
│   ├── __init__.py
│   ├── tweet_fetcher.py    # Handles tweet retrieval (mock/API data)
│   ├── sentiment_analyzer.py # TextBlob sentiment analysis
│   ├── organizer.py        # Core data structures implementation
│   └── visualizer.py       # Matplotlib visualization (optional)
│
└── tests/                  # Unit tests
    └── test_organizer.py   # Comprehensive organizer tests
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip package manager

### Installation

1. **Clone/Navigate to the project directory:**
   ```bash
   cd emotion_tweet_organizer
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the interactive application:**
   ```bash
   python main.py
   ```

   This will launch an interactive menu where you can:
   - Fetch and analyze tweets (customizable count)
   - View organized data by different criteria
   - Generate visualizations
   - Run comprehensive analysis
   - Execute tests

## 🎯 Core Features

### Data Structure Implementation

#### 1. **Queue (collections.deque)**
- **Purpose**: Maintains chronological order of tweets
- **Operations**: FIFO access to latest tweets
- **Use Case**: Timeline view, recent activity tracking

#### 2. **Heap (heapq)**
- **Purpose**: Priority-based tweet ranking by engagement
- **Operations**: Max-heap behavior using negative priorities
- **Use Case**: "Trending" or "Most Popular" tweet identification

#### 3. **Map (Dictionary)**
- **Purpose**: Categorical organization by sentiment/attributes
- **Operations**: Fast lookup and grouping
- **Use Case**: Sentiment-based filtering, user grouping

### Sentiment Analysis
- **Engine**: TextBlob library
- **Classifications**: Positive, Negative, Neutral
- **Metrics**: Polarity (-1 to 1), Subjectivity (0 to 1), Confidence

### Visualization (Optional)
- **Sentiment Distribution**: Pie charts
- **Popularity Analysis**: Bar charts  
- **Engagement Correlation**: Scatter plots
- **Comprehensive Dashboard**: Multi-panel overview

## 💻 Usage Examples

### Interactive Menu System
When you run `python main.py`, you'll see an interactive menu:

```
=== Emotion-Based Tweet Organizer ===
1. Fetch and Analyze Tweets
2. View Latest Tweets (Queue)
3. View Most Popular Tweets (Heap)
4. View Tweets by Sentiment (Map)
5. Search Tweets
6. Show Statistics
7. Generate Visualizations
8. Run Tests
9. Exit

Choose an option (1-9):
```

Each option provides an interactive experience where you can:
- Specify the number of tweets to fetch (1-50)
- Choose sentiment categories (positive/negative/neutral)
- Enter search terms for filtering
- View detailed analysis results

### Basic Usage
```python
from src.tweet_fetcher import TweetFetcher
from src.sentiment_analyzer import SentimentAnalyzer
from src.organizer import TweetOrganizer

# Initialize components
fetcher = TweetFetcher()
analyzer = SentimentAnalyzer()
organizer = TweetOrganizer()

# Fetch and analyze tweets
tweets = fetcher.fetch_tweets(10)
for tweet in tweets:
    analysis = analyzer.analyze_sentiment(tweet.text)
    organizer.add_tweet(tweet, analysis)

# Access organized data
latest = organizer.get_latest_tweets(5)        # Queue
popular = organizer.get_most_popular_tweets(5) # Heap  
positive = organizer.get_tweets_by_sentiment('positive') # Map
```

### Advanced Analysis
```python
# Search functionality
results = organizer.search_tweets("weather")

# Statistical analysis
stats = organizer.get_statistics()
print(f"Total tweets: {stats['total_tweets']}")
print(f"Sentiment distribution: {stats['sentiment_distribution']}")

# Find most emotional content
emotional_tweets = analyzer.find_most_emotional_tweets(tweet_analyses, top_n=3)
```

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_organizer.py -v

# Run tests with coverage
python -m pytest tests/ --cov=src --cov-report=html
```

### Test Coverage
- ✅ Data structure operations (Queue, Heap, Map)
- ✅ Tweet addition and retrieval
- ✅ Sentiment analysis integration
- ✅ Search and filtering functionality
- ✅ Statistics calculation
- ✅ Edge cases and error handling
- ✅ Integration testing

## 📊 Data Structures Deep Dive

### Queue Implementation Details
```python
# Uses collections.deque with maxlen for memory efficiency
tweet_queue = deque(maxlen=100)

# Latest tweets (LIFO for recent-first display)
tweet_queue.appendleft(new_tweet)  # Add to front
latest = list(tweet_queue)[:count]  # Get most recent
```

### Heap Implementation Details  
```python
# Max-heap using negative priorities
heap_node = TweetHeapNode(tweet, -tweet.popularity_score)
heapq.heappush(popularity_heap, heap_node)

# Extract top N popular tweets
popular_tweets = []
for _ in range(count):
    node = heapq.heappop(heap_copy)  # Don't modify original
    popular_tweets.append(node.tweet)
```

### Map Implementation Details
```python
# Categorical organization
sentiment_map = {
    'positive': [],
    'negative': [], 
    'neutral': []
}

# Multi-dimensional mapping
user_map = {}      # tweets by user
time_map = {}      # tweets by time period
```

## 🎨 Visualization Features

When matplotlib is available, the system generates:

1. **Sentiment Distribution** (`sentiment_distribution.png`)
   - Pie chart showing emotional breakdown
   - Color-coded by sentiment type

2. **Popularity Rankings** (`top_tweets_popularity.png`)
   - Horizontal bar chart of top tweets
   - Gradient coloring by engagement score

3. **Engagement Analysis** (`engagement_analysis.png`) 
   - Scatter plot: Likes vs Retweets
   - Trend line for correlation analysis

4. **Comprehensive Dashboard** (`tweet_dashboard.png`)
   - Multi-panel overview combining all visualizations
   - Summary statistics panel

## 🔧 Configuration Options

### TweetFetcher Configuration
```python
# Use mock data (default)
fetcher = TweetFetcher(use_mock_data=True)

# Configure for real Twitter API (when available)
fetcher = TweetFetcher(use_mock_data=False)
```

### SentimentAnalyzer Tuning
```python
analyzer = SentimentAnalyzer()
# Adjust sensitivity thresholds
analyzer.positive_threshold = 0.2  # Default: 0.1
analyzer.negative_threshold = -0.2  # Default: -0.1
```

### TweetOrganizer Limits
```python
organizer = TweetOrganizer()
# Queue has built-in memory management (maxlen=100)
# Heap and Map grow dynamically - use clear_old_tweets() as needed
```

## 🚀 Extension Ideas

### Real Twitter API Integration
1. Get Twitter Developer Account
2. Replace mock data in `tweet_fetcher.py`
3. Add API key configuration
4. Implement rate limiting

### Enhanced Sentiment Analysis
1. Integrate advanced NLP models (spaCy, transformers)
2. Add emotion detection (joy, anger, fear, etc.)
3. Implement confidence scoring improvements
4. Add language detection and support

### Additional Data Structures
1. **Trie**: For hashtag/mention autocomplete
2. **Graph**: For user interaction networks
3. **Bloom Filter**: For duplicate tweet detection
4. **LRU Cache**: For optimized repeated queries

### Advanced Analytics
1. Real-time sentiment tracking
2. Trending topic detection
3. Influence scoring algorithms
4. Geographic sentiment mapping

## 📚 Dependencies

- **tweepy**: Twitter API integration (prepared for future use)
- **textblob**: Natural language processing and sentiment analysis
- **matplotlib**: Data visualization and charting
- **pytest**: Unit testing framework
- **numpy**: Numerical operations (via matplotlib)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Implement changes with tests
4. Run test suite (`python -m pytest tests/`)
5. Commit changes (`git commit -m 'Add amazing feature'`)
6. Push to branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🌐 GitHub Repository

**Repository URL**: https://github.com/xRajbhogx/Emotion-Based-Tweet-Organize

## 👨‍💻 Author

Built as an educational demonstration of data structures in Python with practical NLP integration.

**Project Highlights:**
- Interactive menu-driven interface
- Comprehensive data structure implementations
- Real-world sentiment analysis integration
- Extensive testing coverage (14+ test cases)
- Professional visualization capabilities
- Modular, extensible architecture

---

**🎯 Learning Objectives Achieved:**
- ✅ Practical implementation of Queue, Heap, and Map data structures
- ✅ Integration with real-world NLP libraries (TextBlob)
- ✅ Comprehensive testing and documentation practices
- ✅ Data visualization and analysis techniques
- ✅ Clean, modular code architecture
- ✅ Error handling and edge case management