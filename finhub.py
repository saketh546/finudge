import requests

# Finnhub API details
API_KEY = "d10pf91r01qse6ld88m0d10pf91r01qse6ld88mg"
symbol = "AAPL"  # You can change this to any stock symbol

# API endpoint
url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={API_KEY}"

# Make request
response = requests.get(url)

# Check and parse response
if response.status_code == 200:
    data = response.json()
    
    current_price = data.get("c")
    high_price = data.get("h")
    low_price = data.get("l")
    open_price = data.get("o")
    prev_close = data.get("pc")
    timestamp = data.get("t")

    # Calculate changes
    price_change = current_price - prev_close
    percent_change = (price_change / prev_close) * 100 if prev_close != 0 else 0

    # Display results
    print(f"📈 {symbol} Stock Quote:")
    print(f"  Current Price      : ${current_price}")
    print(f"  High of Day        : ${high_price}")
    print(f"  Low of Day         : ${low_price}")
    print(f"  Open Price         : ${open_price}")
    print(f"  Previous Close     : ${prev_close}")
    print(f"  Timestamp (UNIX)   : {timestamp}")
    print(f"  📊 Price Change     : ${price_change:.2f}")
    print(f"  📈 Percent Change   : {percent_change:.2f}%")

else:
    print("❌ Failed to fetch stock data.")
    print("Status code:", response.status_code)
    print("Response:", response.text)
