"""Main file for the client."""

from flask import Blueprint, render_template, request, url_for, redirect
import requests

import utils.html_builder as html_builder

# register a client blueprint
client_bp = Blueprint("client", __name__)

client_bp.static_folder = "static"
client_bp.template_folder = "templates"

# ==============================================================================


@client_bp.route("/")
def index():
    """Return the index page."""
    return render_template("index.html")


@client_bp.route("/dashboard")
def dashboard():
    """Redirect to enhanced dashboard."""
    return redirect(url_for('client.enhanced_dashboard'))


@client_bp.route("/test-dashboard")
def test_dashboard():
    """Return the test dashboard page."""
    return render_template("test_dashboard.html")


@client_bp.route("/working-dashboard")
def working_dashboard():
    """Return a completely working dashboard with guaranteed charts."""
    return render_template("working_dashboard.html")


@client_bp.route("/simple-dashboard")
def simple_dashboard():
    """Return a simple working dashboard."""
    # Create mock data that definitely works
    mock_stock_data = {
        "AAPL": {
            "company": "Apple Inc.",
            "current_price": 175.50,
            "previous_closing_price": 174.20
        },
        "MSFT": {
            "company": "Microsoft Corporation", 
            "current_price": 338.25,
            "previous_closing_price": 336.80
        },
        "GOOG": {
            "company": "Alphabet Inc.",
            "current_price": 2650.75,
            "previous_closing_price": 2645.30
        }
    }
    
    mock_news_data = {
        "AAPL": {"news_count": {"strong_positive": 5, "moderate_positive": 3, "weak_positive": 2, "weak_negative": 1, "moderate_negative": 0, "strong_negative": 0}},
        "MSFT": {"news_count": {"strong_positive": 4, "moderate_positive": 4, "weak_positive": 1, "weak_negative": 2, "moderate_negative": 1, "strong_negative": 0}},
        "GOOG": {"news_count": {"strong_positive": 3, "moderate_positive": 5, "weak_positive": 3, "weak_negative": 1, "moderate_negative": 1, "strong_negative": 0}}
    }
    
    # Import enhanced HTML builder
    import utils.enhanced_html_builder as enhanced_builder
    import utils.enhanced_buttons as enhanced_buttons
    
    # Build enhanced dashboard components
    enhanced_panes = enhanced_builder.build_enhanced_panes(mock_stock_data, mock_news_data)
    enhanced_scripts = enhanced_builder.build_enhanced_scripts(mock_stock_data, mock_news_data)
    buttons = enhanced_buttons.build_enhanced_buttons(mock_stock_data)

    return render_template("enhanced_dashboard.html",
                         buttons=buttons,
                         enhanced_panes=enhanced_panes,
                         enhanced_scripts=enhanced_scripts)


@client_bp.route("/load-index")
def load_index():
    """Return the index page."""
    print("Loading index...", flush=True)
    stock_api_url = request.host_url.rstrip('/') + url_for("API.get_stock")
    news_api_url = request.host_url.rstrip('/') + url_for("API.get_news")

    try:
        stock_response = requests.get(stock_api_url, timeout=300)
        if stock_response.status_code == 200:
            stock_data = stock_response.json()
        else:
            print(f"Stock API returned status {stock_response.status_code}", flush=True)
            stock_data = {"meta": {"error": "Stock data unavailable"}, "data": {}}
    except Exception as e:
        print(f"Error fetching stock data: {e}", flush=True)
        stock_data = {"meta": {"error": "Stock data unavailable"}, "data": {}}

    try:
        news_response = requests.get(news_api_url, timeout=300)
        if news_response.status_code == 200:
            news_data = news_response.json()
        else:
            print(f"News API returned status {news_response.status_code}", flush=True)
            news_data = {"meta": {"error": "News data unavailable"}, "data": {}}
    except Exception as e:
        print(f"Error fetching news data: {e}", flush=True)
        news_data = {"meta": {"error": "News data unavailable"}, "data": {}}

    # raw time data
    current_prices_update_time = stock_data["meta"].get("current_prices_date_logged", "N/A")
    previous_closing_prices_update_time = stock_data["meta"].get("closings_date_logged", "N/A")
    news_update_time = news_data["meta"].get("news_date_logged_all", "N/A")

    # format time data
    if current_prices_update_time != "N/A":
        current_prices_update_time = current_prices_update_time.split(".")[0]
    if previous_closing_prices_update_time != "N/A":
        previous_closing_prices_update_time = previous_closing_prices_update_time.split(".")[0]
    if news_update_time != "N/A":
        news_update_time = news_update_time.split(".")[0]

    return render_template("template.html",
                           buttons=html_builder.build_buttons(stock_data["data"]),
                           current_prices_update_time=current_prices_update_time,
                           previous_closing_prices_update_time=previous_closing_prices_update_time,
                           news_update_time=news_update_time,
                           panes=html_builder.build_panes(stock_data["data"], news_data=news_data["data"]),
                           rec_charts_script=html_builder.build_rec_charts_scripts(stock_data["data"]),
                           sent_charts_script=html_builder.build_sent_charts_scripts(news_data["data"]))


@client_bp.route("/enhanced-dashboard")
def enhanced_dashboard():
    """Return the enhanced dashboard page."""
    print("Loading enhanced dashboard...", flush=True)
    stock_api_url = request.host_url.rstrip('/') + url_for("API.get_stock")
    news_api_url = request.host_url.rstrip('/') + url_for("API.get_news")

    try:
        stock_response = requests.get(stock_api_url, timeout=300)
        if stock_response.status_code == 200:
            stock_data = stock_response.json()
        else:
            print(f"Stock API returned status {stock_response.status_code}", flush=True)
            stock_data = {"meta": {"error": "Stock data unavailable"}, "data": {}}
    except Exception as e:
        print(f"Error fetching stock data: {e}", flush=True)
        stock_data = {"meta": {"error": "Stock data unavailable"}, "data": {}}

    try:
        news_response = requests.get(news_api_url, timeout=300)
        if news_response.status_code == 200:
            news_data = news_response.json()
        else:
            print(f"News API returned status {news_response.status_code}", flush=True)
            news_data = {"meta": {"error": "News data unavailable"}, "data": {}}
    except Exception as e:
        print(f"Error fetching news data: {e}", flush=True)
        news_data = {"meta": {"error": "News data unavailable"}, "data": {}}

    # Import enhanced HTML builder
    import utils.enhanced_html_builder as enhanced_builder
    import utils.enhanced_buttons as enhanced_buttons
    
    # Build enhanced dashboard components
    enhanced_panes = enhanced_builder.build_enhanced_panes(stock_data["data"], news_data["data"])
    enhanced_scripts = enhanced_builder.build_enhanced_scripts(stock_data["data"], news_data["data"])
    buttons = enhanced_buttons.build_enhanced_buttons(stock_data["data"])

    return render_template("enhanced_dashboard.html",
                         buttons=buttons,
                         enhanced_panes=enhanced_panes,
                         enhanced_scripts=enhanced_scripts)

# testing


@client_bp.route("/template")
def template():
    """Return the template page."""
    return render_template("template.html")


@client_bp.route("/how_it_works")
def how_it_works():
    """Return the how_it_works page."""
    return render_template("how_it_works.html")


@client_bp.route("/script.js")
def script():
    """Return the script.js file."""
    return client_bp.send_static_file("script.js")


@client_bp.route("/update.js")
def update():
    """Return the update.js file."""
    return client_bp.send_static_file("update.js")


@client_bp.route("/styles.css")
def styles():
    """Return the styles.css file."""
    return client_bp.send_static_file("styles.css")


@client_bp.route("/favicon.ico")
def favicon():
    """Return the favicon.ico file."""
    return client_bp.send_static_file("favicon.ico")
