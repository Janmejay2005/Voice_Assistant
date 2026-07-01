import requests
import os
from dotenv import load_dotenv

# 1. Load the vault once
load_dotenv()
news_key = os.getenv("NEWS_API_KEY")

def get_news():
    """Fetches top 3 headlines from India using proper headers to avoid 403 blocks."""
    if not news_key:
        return ["Error: News API key is missing from the .env vault."]
        
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_key}"
    
    # NewsAPI requires a User-Agent header; this tells the server we are a safe browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            news_data = response.json()
            articles = news_data.get("articles", [])
            
            if not articles:
                return ["No articles found. Your API key might still be propagating."]
            
            headlines = []
            for i in range(min(3, len(articles))):
                title = articles[i]["title"]
                if " - " in title:
                    title = title.split(" - ")[0]
                headlines.append(f"Headline number {i+1}: {title}.")
                
            return headlines
            
        elif response.status_code == 403:
            return ["Error 403: Forbidden. NewsAPI requires a valid User-Agent header or your key is restricted."]
        elif response.status_code == 401:
            return ["Error 401: Unauthorized. Check if your News API key is correct."]
        else:
            return [f"Error fetching news. Status Code: {response.status_code}"]
            
    except Exception as e:
        return [f"System failure: Could not connect to news service. Details: {e}"]

# 3. The Execution Lock
if __name__ == "__main__":
    print("Testing News Module with Headers...")
    current_news = get_news()
    for headline in current_news:
        print(headline)