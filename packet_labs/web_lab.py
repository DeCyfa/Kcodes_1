import urllib.parse

def process_checkout(url_link):
    print(f"[*] Raw Intercepted URL: {url_link}")
    
    # Parsing the URL parameters out of the web request string
    parsed_url = urllib.parse.urlparse(url_link)
    parameters = urllib.parse.parse_qs(parsed_url.query)
    
    # Extracting specific variables
    item = parameters.get('item', ['Unknown'])[0]
    price = float(parameters.get('price', [0])[0])
    
    print("-"*45)
    print(f"[!] Server Processing: Item '{item}'")
    print(f"[!] Server Processing: Price Charged: ${price}")
    
    # Business logic validation check
    if price <= 0:
        print("-"*45)
        print("[+!!] VULNERABILITY EXPLOITED! Flaw in validation logic.")
        print("[+] SUCCESS: Item ordered for free due to parameter manipulation.")
    else:
        print("-"*45)
        print("[-] Order processed normally. Fully authorized charge.")

# Scenario A: The normal user link
normal_request = "https://mysite.com/cart?item=leather_jacket&price=250"

# Scenario B: The modified attacker link
manipulated_request = "https://mysite.com/cart?item=leather_jacket&price=0.00"

print("--- RUNNING NORMAL USER SCENARIO ---")
process_checkout(normal_request)

print("\n\n--- RUNNING PARAMETER MANIPULATION ATTACK ---")
process_checkout(manipulated_request)
