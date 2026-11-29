import requests
from twilio.rest import Client

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

VANTAGE_API_KEY = "YI0S9OTZ0HC7CZ7G"

NEWS_API_KEY = "c8bbf0c659f34a28a4e79e0678be78dc"

account_sid = "ACc9ce91b285ea6cd2962c88685ac3b355"
auth_token = "88bf4e91f19cd765fe02092ab30cbd7e"

stock_api_parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": VANTAGE_API_KEY,
}
news_api_parameters = {
    "apiKey": NEWS_API_KEY,
    "qInTitle": "Tesla Inc",
}
# STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

stock_response = requests.get("https://www.alphavantage.co/query", params=stock_api_parameters)
stock_data = stock_response.json()["Time Series (Daily)"]
stock_data_list = [v for k, v in stock_data.items()]
close_stock_price1 = float(stock_data_list[0]["4. close"])
close_stock_price2 = float(stock_data_list[1]["4. close"])
abs_price = abs(close_stock_price1 - close_stock_price2)
percent_diff = round((abs_price / close_stock_price1) * 100)
print(percent_diff)

if close_stock_price1 > close_stock_price2:
    symbol = "🔺"
else:
    symbol = "🔻"

if percent_diff >= 5:
    news_response = requests.get("https://newsapi.org/v2/everything", params=news_api_parameters)
    news_data = news_response.json()["articles"][:3]
    articles = [f"Headline: {article['title']}\nBrief: {article['description']}" for article in news_data]
    for item in articles:
        client = Client(account_sid, auth_token)
        message = client.messages \
            .create(
            body=f"{STOCK}: {symbol}{percent_diff}%\n\n{item}",
            from_='+18126253554',
            to='+918076618129'
        )
        print(message.status)


