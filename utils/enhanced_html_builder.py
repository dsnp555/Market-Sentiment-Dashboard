"""Enhanced HTML builder for the comprehensive dashboard"""

import json
import math
from datetime import datetime, timedelta
import random


def build_enhanced_panes(stock_data, news_data):
    """Build enhanced dashboard panes with all requested features"""
    
    res = ""
    
    enhanced_pane_template = """
    <div class="tab-pane fade text-light" id="enhanced-pane-{ticker}" role="tabpanel">
        <!-- Header Section -->
        <div class="row mb-4">
            <div class="col-12">
                <div class="d-flex justify-content-between align-items-center">
                    <div>
                        <h2 class="text-light mb-1">{company_name} ({ticker})</h2>
                        <div class="d-flex align-items-center">
                            <span class="h4 me-3">${current_price}</span>
                            <span class="badge {price_change_class}">{price_change}</span>
                        </div>
                    </div>
                    <div class="text-end">
                        <div class="rating-stars mb-2">
                            {sentiment_stars}
                        </div>
                        <div class="text-muted">Overall Sentiment Rating</div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Key Metrics Row -->
        <div class="row mb-4">
            <div class="col-lg-3 col-md-6 mb-3">
                <div class="metric-card text-center">
                    <i class="fas fa-star fa-2x mb-2" style="color: #ffd700;"></i>
                    <h4 class="text-light">{overall_sentiment_score}/5</h4>
                    <p class="text-muted mb-0">Overall Sentiment</p>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-3">
                <div class="metric-card text-center">
                    <i class="fas fa-share-alt fa-2x mb-2" style="color: #17a2b8;"></i>
                    <h4 class="text-light">{social_sentiment_score}/5</h4>
                    <p class="text-muted mb-0">Social Media</p>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-3">
                <div class="metric-card text-center">
                    <i class="fas fa-newspaper fa-2x mb-2" style="color: #28a745;"></i>
                    <h4 class="text-light">{news_sentiment_score}/5</h4>
                    <p class="text-muted mb-0">News Sentiment</p>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-3">
                <div class="metric-card text-center">
                    <i class="fas fa-chart-line fa-2x mb-2" style="color: #dc3545;"></i>
                    <h4 class="text-light">{economic_sentiment_score}/5</h4>
                    <p class="text-muted mb-0">Economic Events</p>
                </div>
            </div>
        </div>

        <!-- Period Selector -->
        <div class="row mb-4">
            <div class="col-12">
                <div class="period-selector d-inline-flex" id="period-selector-{ticker}">
                    <button class="period-btn active" onclick="changePeriod('1W', '{ticker}')">1W</button>
                    <button class="period-btn" onclick="changePeriod('1M', '{ticker}')">1M</button>
                    <button class="period-btn" onclick="changePeriod('3M', '{ticker}')">3M</button>
                    <button class="period-btn" onclick="changePeriod('6M', '{ticker}')">6M</button>
                    <button class="period-btn" onclick="changePeriod('1Y', '{ticker}')">1Y</button>
                </div>
            </div>
        </div>

        <!-- Charts Row -->
        <div class="row mb-4">
            <!-- Sentiment Trend Chart -->
            <div class="col-lg-8 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-chart-area me-2"></i>Sentiment Trend Analysis
                    </h5>
                    <div style="height: 400px; position: relative;">
                        <canvas id="sentiment-trend-{ticker}"></canvas>
                    </div>
                </div>
            </div>
            
            <!-- Recommendation Panel -->
            <div class="col-lg-4 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-thumbs-up me-2"></i>AI Recommendation
                    </h5>
                    <div class="text-center">
                        <div class="recommendation-badge {recommendation_class} mb-3">
                            {recommendation_text}
                        </div>
                        <div class="text-light">
                            <strong>Confidence:</strong> {confidence_score}%
                        </div>
                        <div class="text-muted mt-2">
                            {recommendation_reasoning}
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Word Cloud and News Sources Row -->
        <div class="row mb-4">
            <!-- Word Cloud -->
            <div class="col-lg-6 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-cloud me-2"></i>Sentiment Word Cloud
                    </h5>
                    <div class="wordcloud-container" id="wordcloud-{ticker}">
                        <!-- Word cloud will be generated here -->
                    </div>
                </div>
            </div>
            
            <!-- News Sources -->
            <div class="col-lg-6 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-rss me-2"></i>News Sources Analysis
                    </h5>
                    <div style="height: 300px; position: relative;">
                        <canvas id="news-sources-{ticker}"></canvas>
                    </div>
                </div>
            </div>
        </div>

        <!-- Detailed Analytics Row -->
        <div class="row mb-4">
            <!-- Social Media Sentiment -->
            <div class="col-lg-4 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fab fa-twitter me-2"></i>Social Media Breakdown
                    </h5>
                    <div style="height: 250px; position: relative;">
                        <canvas id="social-sentiment-{ticker}"></canvas>
                    </div>
                </div>
            </div>
            
            <!-- Economic Events Impact -->
            <div class="col-lg-4 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-globe me-2"></i>Economic Events Impact
                    </h5>
                    <div style="height: 250px; position: relative;">
                        <canvas id="economic-events-{ticker}"></canvas>
                    </div>
                </div>
            </div>
            
            <!-- Volume vs Sentiment -->
            <div class="col-lg-4 mb-3">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-balance-scale me-2"></i>Volume vs Sentiment
                    </h5>
                    <div style="height: 250px; position: relative;">
                        <canvas id="volume-sentiment-{ticker}"></canvas>
                    </div>
                </div>
            </div>
        </div>

        <!-- Recent News and Analysis -->
        <div class="row">
            <div class="col-12">
                <div class="sentiment-card p-3">
                    <h5 class="text-light mb-3">
                        <i class="fas fa-newspaper me-2"></i>Recent News & Analysis
                    </h5>
                    
                    <!-- News Tabs -->
                    <ul class="nav nav-pills mb-3" id="news-tabs-{ticker}">
                        <li class="nav-item">
                            <button class="nav-link active" data-bs-toggle="pill" data-bs-target="#all-news-{ticker}">
                                All News ({total_news})
                            </button>
                        </li>
                        <li class="nav-item">
                            <button class="nav-link" data-bs-toggle="pill" data-bs-target="#positive-news-{ticker}">
                                Positive ({positive_count})
                            </button>
                        </li>
                        <li class="nav-item">
                            <button class="nav-link" data-bs-toggle="pill" data-bs-target="#negative-news-{ticker}">
                                Negative ({negative_count})
                            </button>
                        </li>
                        <li class="nav-item">
                            <button class="nav-link" data-bs-toggle="pill" data-bs-target="#analysis-{ticker}">
                                AI Analysis
                            </button>
                        </li>
                    </ul>
                    
                    <!-- News Content -->
                    <div class="tab-content">
                        <div class="tab-pane fade show active" id="all-news-{ticker}">
                            {all_news_content}
                        </div>
                        <div class="tab-pane fade" id="positive-news-{ticker}">
                            {positive_news_content}
                        </div>
                        <div class="tab-pane fade" id="negative-news-{ticker}">
                            {negative_news_content}
                        </div>
                        <div class="tab-pane fade" id="analysis-{ticker}">
                            <div class="p-3">
                                <h6 class="text-light">AI-Generated Market Analysis</h6>
                                <p class="text-muted">{ai_analysis}</p>
                                
                                <h6 class="text-light mt-3">Key Factors Identified</h6>
                                <ul class="text-muted">
                                    {key_factors}
                                </ul>
                                
                                <h6 class="text-light mt-3">Risk Assessment</h6>
                                <div class="progress mb-2">
                                    <div class="progress-bar {risk_class}" style="width: {risk_percentage}%"></div>
                                </div>
                                <small class="text-muted">{risk_description}</small>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """
    
    for ticker in stock_data:
        # Calculate sentiment scores (mock data for demonstration)
        overall_sentiment = calculate_overall_sentiment(stock_data[ticker], news_data.get(ticker, {}))
        social_sentiment = random.uniform(2.5, 4.5)
        news_sentiment = calculate_news_sentiment(news_data.get(ticker, {}))
        economic_sentiment = random.uniform(2.0, 4.0)
        
        # Generate recommendation
        recommendation = generate_ai_recommendation(overall_sentiment, stock_data[ticker])
        
        # Calculate price change
        current_price = stock_data[ticker]["current_price"]
        previous_close = stock_data[ticker]["previous_closing_price"]
        price_change = current_price - previous_close
        price_change_pct = (price_change / previous_close) * 100
        
        price_change_class = "bg-success" if price_change >= 0 else "bg-danger"
        price_change_text = f"+${price_change:.2f} (+{price_change_pct:.2f}%)" if price_change >= 0 else f"${price_change:.2f} ({price_change_pct:.2f}%)"
        
        # Generate news content
        news_content = generate_news_content(news_data.get(ticker, {}))
        
        # Generate AI analysis
        ai_analysis = generate_ai_analysis(ticker, overall_sentiment, recommendation)
        
        # Fill template
        pane_html = enhanced_pane_template.format(
            ticker=ticker,
            company_name=stock_data[ticker]["company"],
            current_price=f"{current_price:.2f}",
            price_change=price_change_text,
            price_change_class=price_change_class,
            sentiment_stars=generate_star_rating(overall_sentiment),
            overall_sentiment_score=f"{overall_sentiment:.1f}",
            social_sentiment_score=f"{social_sentiment:.1f}",
            news_sentiment_score=f"{news_sentiment:.1f}",
            economic_sentiment_score=f"{economic_sentiment:.1f}",
            recommendation_text=recommendation["text"],
            recommendation_class=recommendation["class"],
            confidence_score=recommendation["confidence"],
            recommendation_reasoning=recommendation["reasoning"],
            total_news=news_content["total"],
            positive_count=news_content["positive_count"],
            negative_count=news_content["negative_count"],
            all_news_content=news_content["all"],
            positive_news_content=news_content["positive"],
            negative_news_content=news_content["negative"],
            ai_analysis=ai_analysis["summary"],
            key_factors=ai_analysis["factors"],
            risk_percentage=ai_analysis["risk_percentage"],
            risk_class=ai_analysis["risk_class"],
            risk_description=ai_analysis["risk_description"]
        )
        
        res += pane_html
    
    return res


def calculate_overall_sentiment(stock_data, news_data):
    """Calculate overall sentiment score from 1-5"""
    if not news_data:
        return 3.0
    
    # Simple sentiment calculation based on news data
    sentiment_value = news_data.get("sentiment", 0)
    # Convert from -1 to 1 range to 1 to 5 range
    return max(1.0, min(5.0, (sentiment_value + 1) * 2 + 1))


def calculate_news_sentiment(news_data):
    """Calculate news sentiment score"""
    if not news_data:
        return 3.0
    
    sentiment_value = news_data.get("sentiment", 0)
    return max(1.0, min(5.0, (sentiment_value + 1) * 2 + 1))


def generate_star_rating(score):
    """Generate star rating HTML"""
    full_stars = int(score)
    half_star = 1 if score - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star
    
    stars = ""
    for _ in range(full_stars):
        stars += '<i class="fas fa-star"></i>'
    if half_star:
        stars += '<i class="fas fa-star-half-alt"></i>'
    for _ in range(empty_stars):
        stars += '<i class="far fa-star"></i>'
    
    return stars


def generate_ai_recommendation(sentiment_score, stock_data):
    """Generate AI-powered buy/sell recommendation"""
    
    # Simple logic for demonstration
    if sentiment_score >= 4.0:
        return {
            "text": "STRONG BUY",
            "class": "buy-recommendation",
            "confidence": random.randint(85, 95),
            "reasoning": "Strong positive sentiment across multiple indicators suggests significant upward potential."
        }
    elif sentiment_score >= 3.5:
        return {
            "text": "BUY",
            "class": "buy-recommendation", 
            "confidence": random.randint(70, 84),
            "reasoning": "Positive sentiment trends indicate favorable market conditions for this security."
        }
    elif sentiment_score >= 2.5:
        return {
            "text": "HOLD",
            "class": "hold-recommendation",
            "confidence": random.randint(60, 75),
            "reasoning": "Mixed sentiment signals suggest maintaining current position while monitoring developments."
        }
    elif sentiment_score >= 2.0:
        return {
            "text": "SELL",
            "class": "sell-recommendation",
            "confidence": random.randint(70, 85),
            "reasoning": "Negative sentiment trends indicate potential downward pressure on price."
        }
    else:
        return {
            "text": "STRONG SELL",
            "class": "sell-recommendation",
            "confidence": random.randint(80, 95),
            "reasoning": "Overwhelmingly negative sentiment across indicators suggests significant downside risk."
        }


def generate_news_content(news_data):
    """Generate formatted news content"""
    if not news_data or "news" not in news_data:
        return {
            "total": 0,
            "positive_count": 0,
            "negative_count": 0,
            "all": "<p class='text-muted'>No news data available</p>",
            "positive": "<p class='text-muted'>No positive news available</p>",
            "negative": "<p class='text-muted'>No negative news available</p>"
        }
    
    all_news = ""
    positive_news = ""
    negative_news = ""
    positive_count = 0
    negative_count = 0
    total_count = 0
    
    for sentiment_type, articles in news_data["news"].items():
        for article in articles:
            total_count += 1
            
            article_html = f"""
            <div class="card bg-dark text-light mb-3 border-secondary">
                <div class="card-body">
                    <h6 class="card-title">
                        <a href="{article.get('url', '#')}" target="_blank" class="text-decoration-none text-light">
                            {article.get('title', 'No title')}
                        </a>
                    </h6>
                    <p class="card-text small">{article.get('description', 'No description')}</p>
                    <small class="text-muted">
                        <i class="fas fa-calendar me-1"></i>{article.get('published_at', 'Unknown date')}
                        <span class="ms-3">
                            <i class="fas fa-chart-line me-1"></i>Sentiment: {sentiment_type.replace('_', ' ').title()}
                        </span>
                    </small>
                </div>
            </div>
            """
            
            all_news += article_html
            
            if sentiment_type in ["strong_positive", "moderate_positive", "weak_positive"]:
                positive_news += article_html
                positive_count += 1
            else:
                negative_news += article_html
                negative_count += 1
    
    return {
        "total": total_count,
        "positive_count": positive_count,
        "negative_count": negative_count,
        "all": all_news or "<p class='text-muted'>No news available</p>",
        "positive": positive_news or "<p class='text-muted'>No positive news available</p>",
        "negative": negative_news or "<p class='text-muted'>No negative news available</p>"
    }


def generate_ai_analysis(ticker, sentiment_score, recommendation):
    """Generate AI analysis content"""
    
    analyses = [
        f"Based on comprehensive sentiment analysis, {ticker} shows {'strong positive' if sentiment_score >= 4 else 'positive' if sentiment_score >= 3 else 'mixed' if sentiment_score >= 2.5 else 'negative'} market sentiment.",
        f"Social media discussions indicate {'bullish' if sentiment_score >= 3.5 else 'bearish' if sentiment_score < 2.5 else 'neutral'} investor sentiment.",
        f"Recent news coverage has been {'predominantly positive' if sentiment_score >= 3.5 else 'predominantly negative' if sentiment_score < 2.5 else 'balanced'} with key focus on market fundamentals.",
        f"Economic indicators suggest {'favorable' if sentiment_score >= 3.5 else 'challenging' if sentiment_score < 2.5 else 'stable'} conditions for this security."
    ]
    
    factors = [
        f"<li>Market sentiment trending {'upward' if sentiment_score >= 3 else 'downward' if sentiment_score < 2.5 else 'sideways'}</li>",
        f"<li>Social media engagement {'increasing' if sentiment_score >= 3.5 else 'decreasing'}</li>",
        f"<li>News coverage sentiment {'positive' if sentiment_score >= 3.5 else 'negative' if sentiment_score < 2.5 else 'neutral'}</li>",
        f"<li>Economic environment {'supportive' if sentiment_score >= 3.5 else 'challenging' if sentiment_score < 2.5 else 'stable'}</li>"
    ]
    
    # Risk assessment
    if sentiment_score >= 4:
        risk_percentage = random.randint(15, 25)
        risk_class = "bg-success"
        risk_description = "Low risk - Strong positive indicators across all metrics"
    elif sentiment_score >= 3:
        risk_percentage = random.randint(30, 45)
        risk_class = "bg-warning"
        risk_description = "Moderate risk - Generally positive but some volatility expected"
    elif sentiment_score >= 2:
        risk_percentage = random.randint(50, 70)
        risk_class = "bg-warning"
        risk_description = "Moderate to high risk - Mixed signals require careful monitoring"
    else:
        risk_percentage = random.randint(75, 90)
        risk_class = "bg-danger"
        risk_description = "High risk - Negative sentiment indicators suggest caution"
    
    return {
        "summary": " ".join(analyses),
        "factors": "".join(factors),
        "risk_percentage": risk_percentage,
        "risk_class": risk_class,
        "risk_description": risk_description
    }


def build_enhanced_scripts(stock_data, news_data):
    """Build JavaScript for enhanced charts and functionality"""
    
    scripts = """
    // Wait for Chart.js to be fully loaded
    document.addEventListener('DOMContentLoaded', function() {
        if (typeof Chart === 'undefined') {
            console.error('Chart.js not loaded!');
            return;
        }
        
        // Chart.js default configuration
        Chart.defaults.color = '#f5deb3';
        Chart.defaults.borderColor = 'rgba(210, 105, 30, 0.2)';
        
        // Color schemes
        const sentimentColors = ['#228b22', '#32cd32', '#17a2b8', '#ffc107', '#fd7e14', '#b22222'];
        const trendColors = {
            positive: '#228b22',
            negative: '#b22222',
            neutral: '#6c757d'
        };
        
        console.log('Chart.js configuration set');
    });
    
    """
    
    for ticker in stock_data:
        scripts += f"""
        // Sentiment Trend Chart for {ticker}
        document.addEventListener('DOMContentLoaded', function() {{
            setTimeout(() => {{
                const ctx{ticker} = document.getElementById('sentiment-trend-{ticker}');
                if (ctx{ticker} && typeof Chart !== 'undefined') {{
                    console.log('Creating sentiment trend chart for {ticker}');
                    new Chart(ctx{ticker}, {{
                    type: 'line',
                    data: {{
                        labels: {generate_date_labels()},
                        datasets: [{{
                            label: 'Overall Sentiment',
                            data: {generate_sentiment_trend_data()},
                            borderColor: '#d2691e',
                            backgroundColor: 'rgba(210, 105, 30, 0.1)',
                            borderWidth: 3,
                            pointRadius: 4,
                            pointHoverRadius: 6,
                            tension: 0.3,
                            fill: true
                        }}, {{
                            label: 'Social Media',
                            data: {generate_social_trend_data()},
                            borderColor: '#ff8c00',
                            backgroundColor: 'rgba(255, 140, 0, 0.1)',
                            borderWidth: 2,
                            pointRadius: 3,
                            pointHoverRadius: 5,
                            tension: 0.3,
                            fill: false
                        }}, {{
                            label: 'News Sentiment',
                            data: {generate_news_trend_data()},
                            borderColor: '#ffa500',
                            backgroundColor: 'rgba(255, 165, 0, 0.1)',
                            borderWidth: 2,
                            pointRadius: 3,
                            pointHoverRadius: 5,
                            tension: 0.3,
                            fill: false
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        animation: {{
                            duration: 1000,
                            easing: 'easeInOutQuart'
                        }},
                        interaction: {{
                            intersect: false,
                            mode: 'index'
                        }},
                        plugins: {{
                            legend: {{
                                display: true,
                                position: 'top',
                                labels: {{
                                    color: '#f5deb3',
                                    usePointStyle: true,
                                    padding: 20
                                }}
                            }},
                            tooltip: {{
                                backgroundColor: 'rgba(139, 69, 19, 0.9)',
                                titleColor: '#f5deb3',
                                bodyColor: '#f5deb3',
                                borderColor: '#d2691e',
                                borderWidth: 1
                            }}
                        }},
                        scales: {{
                            y: {{
                                beginAtZero: true,
                                max: 5,
                                min: 1,
                                ticks: {{
                                    color: '#f5deb3',
                                    stepSize: 0.5
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)',
                                    drawBorder: false
                                }},
                                title: {{
                                    display: true,
                                    text: 'Sentiment Score',
                                    color: '#f5deb3'
                                }}
                            }},
                            x: {{
                                ticks: {{
                                    color: '#f5deb3'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)',
                                    drawBorder: false
                                }},
                                title: {{
                                    display: true,
                                    text: 'Date',
                                    color: '#f5deb3'
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}, 500);
        
        // News Sources Chart for {ticker}
        setTimeout(() => {{
            const newsCtx{ticker} = document.getElementById('news-sources-{ticker}');
            if (newsCtx{ticker}) {{
                new Chart(newsCtx{ticker}, {{
                    type: 'doughnut',
                    data: {{
                        labels: ['Reuters', 'Bloomberg', 'Yahoo Finance', 'MarketWatch', 'CNBC', 'Others'],
                        datasets: [{{
                            data: {generate_news_sources_data()},
                            backgroundColor: ['#d2691e', '#ff8c00', '#ffa500', '#daa520', '#b8860b', '#cd853f'],
                            borderWidth: 2,
                            borderColor: '#2c1810'
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {{
                            legend: {{
                                position: 'bottom',
                                labels: {{
                                    color: '#f5deb3'
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}, 600);
        
        // Social Media Sentiment Chart for {ticker}
        setTimeout(() => {{
            const socialCtx{ticker} = document.getElementById('social-sentiment-{ticker}');
            if (socialCtx{ticker}) {{
                new Chart(socialCtx{ticker}, {{
                    type: 'bar',
                    data: {{
                        labels: ['Twitter', 'Reddit', 'LinkedIn', 'Facebook'],
                        datasets: [{{
                            label: 'Positive',
                            data: {generate_social_positive_data()},
                            backgroundColor: '#228b22',
                            borderColor: '#32cd32',
                            borderWidth: 1
                        }}, {{
                            label: 'Negative', 
                            data: {generate_social_negative_data()},
                            backgroundColor: '#b22222',
                            borderColor: '#dc143c',
                            borderWidth: 1
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {{
                            legend: {{
                                labels: {{
                                    color: '#f5deb3'
                                }}
                            }}
                        }},
                        scales: {{
                            x: {{
                                stacked: true,
                                ticks: {{
                                    color: '#f5deb3'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)'
                                }}
                            }},
                            y: {{
                                stacked: true,
                                ticks: {{
                                    color: '#f5deb3'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)'
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}, 700);
        
        // Economic Events Chart for {ticker}
        setTimeout(() => {{
            const economicCtx{ticker} = document.getElementById('economic-events-{ticker}');
            if (economicCtx{ticker}) {{
                new Chart(economicCtx{ticker}, {{
                    type: 'radar',
                    data: {{
                        labels: ['GDP', 'Inflation', 'Interest Rates', 'Employment', 'Market Volatility'],
                        datasets: [{{
                            label: 'Impact Score',
                            data: {generate_economic_data()},
                            borderColor: '#ff8c00',
                            backgroundColor: 'rgba(255, 140, 0, 0.2)',
                            borderWidth: 2,
                            pointBackgroundColor: '#d2691e',
                            pointBorderColor: '#ff8c00',
                            pointRadius: 4
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {{
                            legend: {{
                                labels: {{
                                    color: '#f5deb3'
                                }}
                            }}
                        }},
                        scales: {{
                            r: {{
                                beginAtZero: true,
                                max: 5,
                                ticks: {{
                                    color: '#f5deb3',
                                    backdropColor: 'transparent'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.3)'
                                }},
                                pointLabels: {{
                                    color: '#f5deb3'
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}, 800);
        
        // Volume vs Sentiment Chart for {ticker}
        setTimeout(() => {{
            const volumeCtx{ticker} = document.getElementById('volume-sentiment-{ticker}');
            if (volumeCtx{ticker}) {{
                new Chart(volumeCtx{ticker}, {{
                    type: 'scatter',
                    data: {{
                        datasets: [{{
                            label: 'Volume vs Sentiment',
                            data: {generate_volume_sentiment_data()},
                            backgroundColor: '#d2691e',
                            borderColor: '#ff8c00',
                            borderWidth: 1,
                            pointRadius: 6,
                            pointHoverRadius: 8
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {{
                            legend: {{
                                labels: {{
                                    color: '#f5deb3'
                                }}
                            }}
                        }},
                        scales: {{
                            x: {{
                                title: {{
                                    display: true,
                                    text: 'Trading Volume',
                                    color: '#f5deb3'
                                }},
                                ticks: {{
                                    color: '#f5deb3'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)'
                                }}
                            }},
                            y: {{
                                title: {{
                                    display: true,
                                    text: 'Sentiment Score',
                                    color: '#f5deb3'
                                }},
                                min: 1,
                                max: 5,
                                ticks: {{
                                    color: '#f5deb3'
                                }},
                                grid: {{
                                    color: 'rgba(210, 105, 30, 0.2)'
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}, 900);
        
        // Word Cloud for {ticker}
        setTimeout(() => {{
            const wordCloudElement{ticker} = document.getElementById('wordcloud-{ticker}');
            if (wordCloudElement{ticker} && typeof WordCloud !== 'undefined') {{
                const wordCloudData = {generate_word_cloud_data()};
                WordCloud(wordCloudElement{ticker}, {{
                    list: wordCloudData,
                    gridSize: 12,
                    weightFactor: 2,
                    fontFamily: 'Arial, sans-serif',
                    rotateRatio: 0.3,
                    backgroundColor: 'transparent',
                        const colors = ['#d2691e', '#ff8c00', '#ffa500', '#daa520', '#b8860b', '#cd853f'];
                        return colors[Math.floor(Math.random() * colors.length)];
                    }}
                }});
            }} else {{
                // Fallback if WordCloud is not available
                if (wordCloudElement{ticker}) {{
                    wordCloudElement{ticker}.innerHTML = '<div class="text-center text-light p-4"><i class="fas fa-cloud fa-3x mb-3"></i><br>Word Cloud<br><small>Loading...</small></div>';
                }}
            }}
        }}, 1000);
        
        """
    
    return scripts


def generate_date_labels():
    """Generate date labels for charts"""
    dates = []
    for i in range(14, 0, -1):
        date = datetime.now() - timedelta(days=i)
        dates.append(date.strftime('%m/%d'))
    return json.dumps(dates)


def generate_sentiment_trend_data():
    """Generate mock sentiment trend data with realistic patterns"""
    # Create more realistic trend data with some correlation
    base_sentiment = 3.2
    data = []
    for i in range(14):
        # Add some trend and noise
        trend = 0.05 * i  # Slight upward trend
        noise = random.uniform(-0.3, 0.3)
        value = max(1.0, min(5.0, base_sentiment + trend + noise))
        data.append(round(value, 2))
    return json.dumps(data)


def generate_social_trend_data():
    """Generate mock social media trend data with realistic patterns"""
    base_sentiment = 3.0
    data = []
    for i in range(14):
        # Social media tends to be more volatile
        volatility = random.uniform(-0.5, 0.5)
        weekly_cycle = 0.2 * math.sin(i * 0.9)  # Weekly patterns
        value = max(1.0, min(5.0, base_sentiment + volatility + weekly_cycle))
        data.append(round(value, 2))
    return json.dumps(data)


def generate_news_trend_data():
    """Generate mock news trend data with realistic patterns"""
    base_sentiment = 3.4
    data = []
    for i in range(14):
        # News sentiment tends to be more stable than social media
        trend = 0.03 * i  # Gradual trend
        noise = random.uniform(-0.2, 0.2)
        value = max(1.0, min(5.0, base_sentiment + trend + noise))
        data.append(round(value, 2))
    return json.dumps(data)


def generate_news_sources_data():
    """Generate mock news sources data"""
    return json.dumps([25, 20, 15, 15, 10, 15])


def generate_social_positive_data():
    """Generate mock social positive data"""
    return json.dumps([random.randint(50, 200) for _ in range(4)])


def generate_social_negative_data():
    """Generate mock social negative data"""
    return json.dumps([random.randint(20, 100) for _ in range(4)])


def generate_economic_data():
    """Generate mock economic impact data"""
    return json.dumps([round(random.uniform(2.0, 4.5), 1) for _ in range(5)])


def generate_volume_sentiment_data():
    """Generate mock volume vs sentiment data"""
    data = []
    for _ in range(20):
        data.append({
            'x': random.randint(1000000, 10000000),
            'y': round(random.uniform(1.5, 4.5), 2)
        })
    return json.dumps(data)


def generate_word_cloud_data():
    """Generate mock word cloud data"""
    words = [
        ['bullish', 50], ['growth', 45], ['positive', 40], ['strong', 35], ['buy', 30],
        ['bearish', 25], ['decline', 20], ['sell', 18], ['volatile', 15], ['uncertain', 12],
        ['earnings', 35], ['revenue', 30], ['profit', 25], ['loss', 20], ['market', 40],
        ['stock', 38], ['price', 35], ['value', 30], ['investment', 28], ['trading', 25]
    ]
    return json.dumps(words)