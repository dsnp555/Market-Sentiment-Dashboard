"""Enhanced button builder for the new dashboard"""


def build_enhanced_buttons(stock_data):
    """Build enhanced navigation buttons for the dashboard"""
    
    res = ""
    
    button_template = """
    <button class="nav-link mb-2 text-start" id="enhanced-tab-{ticker}" data-bs-toggle="pill" 
            data-bs-target="#enhanced-pane-{ticker}" type="button" role="tab" 
            aria-controls="enhanced-pane-{ticker}" aria-selected="false"
            onclick="showEnhancedPane('{ticker}')">
        <div class="d-flex justify-content-between align-items-center">
            <div>
                <div class="fw-bold">{ticker}</div>
                <div class="small text-muted">{company_name}</div>
            </div>
            <div class="text-end">
                <div class="fw-bold">${current_price}</div>
                <div class="small {change_class}">{change_text}</div>
            </div>
        </div>
    </button>
    """
    
    for ticker in stock_data:
        current_price = stock_data[ticker]["current_price"]
        previous_close = stock_data[ticker]["previous_closing_price"]
        price_change = current_price - previous_close
        price_change_pct = (price_change / previous_close) * 100
        
        change_class = "text-success" if price_change >= 0 else "text-danger"
        change_text = f"+{price_change_pct:.2f}%" if price_change >= 0 else f"{price_change_pct:.2f}%"
        
        button_html = button_template.format(
            ticker=ticker,
            company_name=stock_data[ticker]["company"],
            current_price=f"{current_price:.2f}",
            change_class=change_class,
            change_text=change_text
        )
        
        res += button_html
    
    return res