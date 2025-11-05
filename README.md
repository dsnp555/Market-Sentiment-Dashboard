# 📈 Enhanced Market Sentiment Dashboard

A comprehensive real-time market sentiment analysis platform that combines stock data, news sentiment, social media analysis, and AI-powered investment recommendations.

![Dashboard Preview](preview.png)

## 🌟 Features

### 📊 **Comprehensive Sentiment Analysis**
- **Overall Sentiment Rating** (1-5 stars) for each security
- **Multi-source Analysis**: Social Media, News, Economic Events
- **Real-time Updates** with live market data
- **Interactive Charts** with beautiful visualizations

### 🤖 **AI-Powered Recommendations**
- **Buy/Sell/Hold Recommendations** with confidence scores
- **Risk Assessment** with visual progress indicators
- **Qualitative Analysis** using advanced sentiment processing
- **Dynamic Reasoning** based on multiple data sources

### 📰 **News & Social Media Integration**
- **Multi-source News Aggregation**: Reuters, Bloomberg, Yahoo Finance, MarketWatch, CNBC
- **Social Media Sentiment**: Twitter, Reddit, LinkedIn, Facebook analysis
- **Sentiment Classification**: Positive, Negative, Neutral categorization
- **Real-time News Updates** with sentiment scoring

### 📈 **Advanced Analytics**
- **Sentiment Trend Analysis** with period selection (1W, 1M, 3M, 6M, 1Y)
- **Word Cloud Visualization** showing key sentiment terms
- **Volume vs Sentiment Correlation** analysis
- **Economic Events Impact** assessment
- **Interactive Dashboard** with responsive design

### 🌍 **Global Stock Coverage**
- **US Stocks**: AAPL, MSFT, GOOG, AMZN, NVDA, META, TSLA, NFLX, AMD, and more
- **Indian Stocks**: Tata Motors, Infosys, Wipro, HDFC Bank, ICICI Bank, and more
- **Search Functionality** to quickly find securities
- **Real-time Price Updates** with percentage changes

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Firebase account with Realtime Database
- MarketAux API key (for news data)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Market-Sentiment-main
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
# Copy the template
copy .env.template .env

# Edit .env file with your credentials:
MARKETAUX_API_TOKEN=your_marketaux_api_token
FIREBASE_DB_URL=your_firebase_database_url
```

### 5. Set Up Firebase
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or select existing one
3. Enable **Realtime Database**
4. Go to **Project Settings** → **Service Accounts**
5. Click **Generate new private key**
6. Save the JSON file as `serviceAccountKey.json` in the project root

### 6. Get MarketAux API Key
1. Visit [MarketAux](https://www.marketaux.com/)
2. Sign up for a free account
3. Get your API token
4. Add it to your `.env` file

### 7. Run the Application
```bash
python -m app
```

### 8. Access the Dashboard
- **Main Dashboard**: http://127.0.0.1:5000/
- **Enhanced Dashboard**: http://127.0.0.1:5000/enhanced-dashboard
- **Working Dashboard**: http://127.0.0.1:5000/working-dashboard ⭐ **Recommended**

## 📁 Project Structure

```
Market-Sentiment-main/
├── 📁 api/                     # Backend API logic
│   ├── 📁 data/               # Data processing modules
│   │   ├── companies.csv      # Stock symbols and company names
│   │   ├── data.py           # Data storage class
│   │   ├── firebase_db.py    # Firebase database integration
│   │   ├── news.py           # News data processing
│   │   └── stock.py          # Stock data processing
│   ├── api.py                # Main API routes
│   └── index.py              # API index
├── 📁 client/                 # Frontend application
│   ├── 📁 static/            # CSS, JS, images
│   │   └── styles.css        # Custom styling
│   ├── 📁 templates/         # HTML templates
│   │   ├── index.html        # Loading page
│   │   ├── template.html     # Original dashboard
│   │   ├── enhanced_dashboard.html  # Advanced features
│   │   ├── working_dashboard.html   # ⭐ Main dashboard
│   │   └── test_dashboard.html      # Testing interface
│   └── client.py             # Frontend routes
├── 📁 utils/                  # Utility functions
│   ├── enhanced_buttons.py   # Enhanced button generation
│   ├── enhanced_html_builder.py  # Advanced HTML building
│   └── html_builder.py       # Basic HTML building
├── 📁 config/                 # Configuration files
├── .env                      # Environment variables
├── .env.template            # Environment template
├── app.py                   # ⭐ Main Flask application
├── requirements.txt         # Python dependencies
├── serviceAccountKey.json   # Firebase credentials
└── README.md               # This file
```

## 🛠️ Technology Stack

### **Backend**
- **Flask** - Web framework
- **Firebase Realtime Database** - Data storage
- **Yahoo Finance API** (via yahooquery) - Stock data
- **MarketAux API** - News data
- **Python-dotenv** - Environment management

### **Frontend**
- **Bootstrap 5** - UI framework
- **Chart.js** - Interactive charts
- **WordCloud2.js** - Word cloud visualization
- **Font Awesome** - Icons
- **Custom CSS** - Warm earth-tone theme

### **Data Sources**
- **Yahoo Finance** - Real-time stock prices, historical data, analyst recommendations
- **MarketAux** - News articles with sentiment analysis
- **Firebase** - Data caching and storage
- **Multiple News Sources** - Reuters, Bloomberg, CNBC, MarketWatch

## 🎯 Dashboard Features

### **Main Dashboard Components**

#### 1. **Stock Selection Sidebar**
- Search functionality for quick stock finding
- Real-time price updates with percentage changes
- Support for 20+ US and Indian stocks
- Responsive design for mobile devices

#### 2. **Sentiment Metrics**
- **Overall Sentiment** (1-5 star rating)
- **Social Media Sentiment** from multiple platforms
- **News Sentiment** from various sources
- **Economic Events Impact** analysis

#### 3. **Interactive Charts**
- **Sentiment Trend Analysis** - Multi-line chart showing sentiment over time
- **News Sources Analysis** - Doughnut chart of news source distribution
- **Social Media Breakdown** - Stacked bar chart by platform
- **Economic Events Impact** - Radar chart of economic factors
- **Volume vs Sentiment** - Scatter plot correlation analysis
- **Word Cloud** - Dynamic visualization of sentiment terms

#### 4. **AI-Powered Analysis**
- **Investment Recommendations** (Strong Buy, Buy, Hold, Sell, Strong Sell)
- **Confidence Scores** (percentage-based)
- **Risk Assessment** with visual indicators
- **Qualitative Reasoning** for each recommendation

#### 5. **News & Analysis**
- **Categorized News** (All, Positive, Negative)
- **AI Analysis Tab** with comprehensive market analysis
- **Real-time Updates** with sentiment classification
- **Source Attribution** for credibility

## 📊 Supported Stocks

### **🇺🇸 US Stocks (20+)**
| Ticker | Company | Sector |
|--------|---------|--------|
| AAPL | Apple Inc. | Technology |
| MSFT | Microsoft Corp. | Technology |
| GOOG | Alphabet Inc. | Technology |
| AMZN | Amazon Inc. | E-commerce |
| NVDA | NVIDIA Corp. | Semiconductors |
| META | Meta Platforms | Social Media |
| TSLA | Tesla Inc. | Automotive |
| NFLX | Netflix Inc. | Entertainment |
| AMD | Advanced Micro Devices | Semiconductors |
| CRM | Salesforce Inc. | Software |
| ORCL | Oracle Corp. | Software |
| ADBE | Adobe Inc. | Software |
| INTC | Intel Corp. | Semiconductors |
| PYPL | PayPal Holdings | Fintech |
| UBER | Uber Technologies | Transportation |
| SPOT | Spotify Technology | Entertainment |
| BABA | Alibaba Group | E-commerce |
| SHOP | Shopify Inc. | E-commerce |
| COIN | Coinbase Global | Cryptocurrency |
| SQ | Block Inc. | Fintech |

### **🇮🇳 Indian Stocks (US-listed ADRs)**
| Ticker | Company | Sector |
|--------|---------|--------|
| TTM | Tata Motors ADR | Automotive |
| INFY | Infosys Ltd. | IT Services |
| WIT | Wipro Ltd. | IT Services |
| HDB | HDFC Bank ADR | Banking |
| IBN | ICICI Bank ADR | Banking |
| RDY | Dr Reddy's Labs ADR | Pharmaceuticals |
| VEDL | Vedanta Ltd ADR | Mining |
| MMYT | MakeMyTrip Ltd | Travel |
| SIFY | Sify Technologies | Technology |

## 🔧 Configuration

### **Environment Variables**
```env
# MarketAux API (for news data)
MARKETAUX_API_TOKEN=your_api_token_here

# Firebase Realtime Database
FIREBASE_DB_URL=https://your-project-default-rtdb.firebaseio.com
```

### **Firebase Setup**
1. Create Firebase project
2. Enable Realtime Database
3. Download service account key
4. Save as `serviceAccountKey.json` in project root

### **API Rate Limiting**
- **Stock Data**: Updates every 60 minutes (historical) / 30 seconds (current prices)
- **News Data**: Updates based on availability
- **Retry Logic**: 3 attempts with exponential backoff
- **Caching**: Firebase-based caching to reduce API calls

## 🚀 Running the Application

### **Development Mode**
```bash
# Activate virtual environment
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run the application
python -m app

# Access the dashboard
# Main: http://127.0.0.1:5000/
# Enhanced: http://127.0.0.1:5000/enhanced-dashboard
# Working: http://127.0.0.1:5000/working-dashboard
```

### **Production Deployment**
```bash
# Using Gunicorn (recommended)
gunicorn -c config/gunicorn_conf.py app:app

# Or with custom settings
gunicorn --bind 0.0.0.0:8000 --workers 4 app:app
```

## 🧪 Testing

### **Test Stock API Connection**
```bash
python test_stocks.py
```

### **Test Dashboard Components**
- **Chart Testing**: http://127.0.0.1:5000/test-dashboard
- **Simple Dashboard**: http://127.0.0.1:5000/simple-dashboard
- **Working Dashboard**: http://127.0.0.1:5000/working-dashboard

## 🎨 UI/UX Features

### **Design Theme**
- **Warm Earth Tones**: Professional brown/orange gradient theme
- **Glassmorphism Effects**: Modern translucent design elements
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Interactive Elements**: Hover effects and smooth transitions

### **User Experience**
- **Search Functionality**: Quick stock lookup
- **Real-time Updates**: Live data refresh
- **Interactive Charts**: Hover tooltips and zoom capabilities
- **Tab Navigation**: Easy switching between different views
- **Loading States**: Smooth loading indicators

## 📡 API Endpoints

### **Stock Data**
- `GET /api/stock_data` - Real-time stock prices and historical data
- Returns: Current prices, previous close, historical data, analyst recommendations

### **News Data**
- `GET /api/news_data` - Sentiment-analyzed news articles
- Returns: Categorized news with sentiment scores

### **Dashboard Routes**
- `GET /` - Main loading page
- `GET /load-index` - Original dashboard
- `GET /enhanced-dashboard` - Advanced features dashboard
- `GET /working-dashboard` - ⭐ **Recommended main dashboard**

## 🔍 Troubleshooting

### **Common Issues**

#### **1. Firebase Connection Error**
```
ValueError: Invalid database URL: "None"
```
**Solution**: Ensure `.env` file exists with correct `FIREBASE_DB_URL`

#### **2. Stock Data Errors**
```
Error getting stock data: 'TICKER'
```
**Solution**: Some stock symbols may not be available. Check Yahoo Finance for valid symbols.

#### **3. Charts Not Displaying**
**Solution**: 
- Check browser console for JavaScript errors
- Ensure Chart.js is loading properly
- Try the test dashboard: `/test-dashboard`

#### **4. News Data Missing**
**Solution**: Verify MarketAux API token in `.env` file

### **Debug Mode**
```bash
# Enable Flask debug mode
export FLASK_DEBUG=1  # Linux/macOS
set FLASK_DEBUG=1     # Windows

python -m app
```

## 📈 Performance Optimization

### **Caching Strategy**
- **Firebase Caching**: Reduces API calls by storing recent data
- **Update Intervals**: Optimized to balance freshness and API limits
- **Error Handling**: Graceful fallbacks when APIs are unavailable

### **Rate Limiting**
- **Stock Data**: 60-minute intervals for historical data
- **Current Prices**: 30-second intervals
- **News Data**: On-demand with caching
- **Retry Logic**: Exponential backoff for failed requests

## 🔐 Security

### **Environment Variables**
- API keys stored in `.env` file (not in version control)
- Firebase credentials in separate JSON file
- No hardcoded sensitive information

### **Best Practices**
- Input validation for all user inputs
- Secure API key management
- Error handling without exposing internal details

## 🤝 Contributing

### **Adding New Stocks**
1. Edit `api/data/companies.csv`
2. Add ticker symbol and company name
3. Restart the application

### **Adding New Features**
1. Backend: Add routes in `api/api.py`
2. Frontend: Add templates in `client/templates/`
3. Styling: Update `client/static/styles.css`

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

### **Data Sources**
- **Yahoo Finance** - Stock market data via [yahooquery](https://pypi.org/project/yahooquery/)
- **MarketAux** - News sentiment analysis via [MarketAux API](https://www.marketaux.com/)
- **Firebase** - Real-time database for caching

### **Technologies**
- **Flask** - Web framework
- **Bootstrap 5** - UI components
- **Chart.js** - Interactive charts
- **WordCloud2.js** - Word cloud visualization
- **Font Awesome** - Icons

## 📞 Support

### **Getting Help**
1. Check the troubleshooting section above
2. Run `python test_stocks.py` to verify API connectivity
3. Check browser console for JavaScript errors
4. Ensure all environment variables are set correctly

### **Dashboard URLs**
- **Main Application**: http://127.0.0.1:5000/
- **Working Dashboard**: http://127.0.0.1:5000/working-dashboard ⭐
- **Enhanced Dashboard**: http://127.0.0.1:5000/enhanced-dashboard
- **Test Dashboard**: http://127.0.0.1:5000/test-dashboard

---

## 🎯 Quick Start Summary

```bash
# 1. Setup
git clone <repo>
cd Market-Sentiment-main
python -m venv venv
.\venv\Scripts\activate

# 2. Install
pip install -r requirements.txt

# 3. Configure
copy .env.template .env
# Edit .env with your API keys
# Add serviceAccountKey.json from Firebase

# 4. Run
python -m app

# 5. Visit
# http://127.0.0.1:5000/working-dashboard
```

**🎉 Enjoy your comprehensive market sentiment analysis dashboard!**#   M a r k e t - S e n t i m e n t - D a s h b o a r d  
 