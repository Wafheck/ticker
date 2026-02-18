import requests
import json

url = "https://gamma-api.polymarket.com/events"
params = {
    "active": "true",
    "closed": "false",
    "limit": 5
}

print("Fetching active markets from Polymarket...\n")
response = requests.get(url, params=params)

if response.status_code == 200:
    events_data = response.json()
    
    for index, event in enumerate(events_data, 1):
        event_title = event.get('title', 'No Title')
        print(f"EVENT: {event_title}")
        print("-" * 40)
        
        # Iterate through all markets under this specific event
        markets = event.get('markets', [])
        for market in markets:
            market_question = market.get('question', 'No Question')
            
            # Skip markets that are already resolved/closed
            if market.get('closed'):
                continue
            
            # Polymarket returns these as JSON strings, so we parse them into Python lists
            outcomes_str = market.get('outcomes', '[]')
            prices_str = market.get('outcomePrices', '[]')
            
            try:
                outcomes = json.loads(outcomes_str)
                prices = json.loads(prices_str)
                
                print(f"  [ACTIVE] {market_question}")
                
                # Pair the outcome (e.g., "Yes") with the price (e.g., "0.135")
                for outcome, price in zip(outcomes, prices):
                    percentage = float(price) * 100
                    print(f"     -> {outcome}: {percentage:.1f}%")
            except json.JSONDecodeError:
                print(f"  [Error] Could not parse odds for: {market_question}")
        print("\n")
else:
    print(f"Failed to fetch data. Error code: {response.status_code}")