import requests
import json
from tabulate import tabulate

# 🔄 Step 1: Auto-fetch top 10 coins from CoinGecko
def fetch_top_coins():
    print("📡 Fetching live data from CoinGecko...")
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1,
        "sparkline": False
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        with open("top_coins.json", "w") as file:
            json.dump(data, file, indent=4)

        print("✅ Data saved to top_coins.json")
        return data
    except Exception as e:
        print(f"❌ Error fetching data: {e}")
        return []

# 📊 Step 2: Display coins in a table
def display_table(coins):
    headers = ["Name", "Symbol", "Price (USD)", "24h Change (%)"]
    table = []

    for coin in coins:
        name = coin["name"]
        symbol = coin["symbol"].upper()
        price = f"${coin['current_price']:,}"
        change = coin["price_change_percentage_24h"]
        change_str = f"+{change:.2f}%" if change >= 0 else f"{change:.2f}%"

        table.append([name, symbol, price, change_str])

    print(tabulate(table, headers=headers, tablefmt="grid"))

# 🎯 Step 3: Filter coins based on user choice
def filter_menu(coins):
    while True:
        print("\n📊 Filter Options:")
        print("1. Show coins pumping more than 5%")
        print("2. Show coins dropping (negative % change)")
        print("3. Show coins priced under $10")
        print("4. Sort all by 24h % change (High to Low)")
        print("5. Exit")

        choice = input("👉 Enter your choice (1-5): ").strip()

        if choice == "1":
            filtered = [c for c in coins if c["price_change_percentage_24h"] > 5]
            print("\n🚀 Coins pumping more than 5%:")
            display_table(filtered if filtered else [{"name":"❌ No coins pumping", "symbol":"-", "current_price":0, "price_change_percentage_24h":0}])

        elif choice == "2":
            filtered = [c for c in coins if c["price_change_percentage_24h"] < 0]
            print("\n📉 Coins that dropped in 24h:")
            display_table(filtered if filtered else [{"name":"✅ All coins up", "symbol":"-", "current_price":0, "price_change_percentage_24h":0}])

        elif choice == "3":
            filtered = [c for c in coins if c["current_price"] < 10]
            print("\n💸 Coins priced under $10:")
            display_table(filtered if filtered else [{"name":"❌ None under $10", "symbol":"-", "current_price":0, "price_change_percentage_24h":0}])

        elif choice == "4":
            sorted_coins = sorted(coins, key=lambda c: c["price_change_percentage_24h"], reverse=True)
            print("\n📈 All coins sorted by % change (High to Low):")
            display_table(sorted_coins)

        elif choice == "5":
            print("👋 Exiting filter menu. Bye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")

# 🔧 Run everything
coins_data = fetch_top_coins()
if coins_data:
    filter_menu(coins_data)
else:
    print("❌ No data to display.")
