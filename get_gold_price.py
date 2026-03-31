import requests
import json
from datetime import datetime

class GoldPriceFetcher:
    def __init__(self):
        self.base_url = "https://www.24gold.in"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def get_gold_price(self):
        """
        Fetch current gold price in India from 24gold
        Returns: Dictionary with gold price information
        """
        try:
            response = requests.get(f"{self.base_url}/api/today", headers=self.headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            return data
        
        except requests.exceptions.RequestException as e:
            print(f"Error fetching gold price: {e}")
            return None
    
    def parse_price_data(self, data):
        """
        Parse and format the gold price data
        """
        if not data:
            return None
        
        try:
            price_info = {
                'timestamp': datetime.now().isoformat(),
                'gold_price_per_gram': data.get('price', 'N/A'),
                'currency': 'INR',
                'source': '24gold'
            }
            return price_info
        except Exception as e:
            print(f"Error parsing data: {e}")
            return None
    
    def display_price(self, price_data):
        """
        Display gold price in a formatted way
        """
        if not price_data:
            print("Unable to fetch gold price")
            return
        
        print("=" * 50)
        print("CURRENT GOLD PRICE IN INDIA (24gold)")
        print("=" * 50)
        print(f"Timestamp: {price_data['timestamp']}")
        print(f"Gold Price (Per Gram): ₹{price_data['gold_price_per_gram']} {price_data['currency']}")
        print(f"Source: {price_data['source']}")
        print("=" * 50)

def main():
    """
    Main function to run the gold price fetcher
    """
    fetcher = GoldPriceFetcher()
    print("Fetching gold price from 24gold...")
    
    gold_data = fetcher.get_gold_price()
    parsed_data = fetcher.parse_price_data(gold_data)
    fetcher.display_price(parsed_data)
    
    if parsed_data:
        print("\nJSON Format:")
        print(json.dumps(parsed_data, indent=2))

if __name__ == "__main__":
    main()