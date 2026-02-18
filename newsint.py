import requests


# Your personal key to access the news database
NEWS_API_KEY = "YOUR_API_KEY_HERE"

def get_news_for_event(search_query):
    print(f"Searching for news about: '{search_query}'...\n")
    
    # The endpoint for searching all articles
    url = "https://newsapi.org/v2/everything"
    
    # Parameters to filter our search
    params = {
        "q": search_query,          # The topic we are searching for
        "apiKey": "5ae51b3c0b784b5d9a37bfcc24ea96a1",     # Your authentication key
        "language": "en",           # English articles only
        "sortBy": "relevancy",      # Get the most relevant articles first
        "pageSize": 3               # Limit to top 3 articles to keep it clean
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        news_data = response.json()
        articles = news_data.get("articles", [])
        
        if not articles:
            print("No recent news found for this topic.")
            return
            
        # Loop through the top 3 articles and print their source, title, and a snippet
        for i, article in enumerate(articles, 1):
            source = article.get("source", {}).get("name", "Unknown Source")
            title = article.get("title", "No Title")
            description = article.get("description", "No description available.")
            
            print(f"{i}. [{source}] {title}")
            print(f"   Snippet: {description}\n")
    else:
        print(f"Failed to fetch news. Error: {response.status_code} - {response.text}")

