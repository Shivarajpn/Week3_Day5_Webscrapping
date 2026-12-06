import requests
from bs4 import BeautifulSoup

# News website URL
URL = "https://www.bbc.com/news?utm_source=chatgpt.com"

# CSS selector identified using Chrome Inspect
SELECTOR = 'h2[data-testid="card-headline"]'

# Browser User-Agent
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Fetch webpage
    response = requests.get(
        URL,
        headers=headers,
        timeout=15
    )

    # Check HTTP status
    print("Status Code:", response.status_code)

    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract headlines
    items = soup.select(SELECTOR)

    headlines = []
    seen = set()

    for item in items:
        headline = item.get_text(" ", strip=True)

        if headline and headline not in seen:
            headlines.append(headline)
            seen.add(headline)

        if len(headlines) == 5:
            break

    # Display results
    print("\nTOP 5 NEWS HEADLINES")
    print("-" * 50)

    if not headlines:
        print("No headlines found. Check the CSS selector.")

    else:
        for i, headline in enumerate(headlines, 1):
            print(f"{i}. {headline}")

        if len(headlines) < 5:
            print(f"\nOnly {len(headlines)} unique headlines found.")

except requests.exceptions.RequestException as e:
    print("Website request failed:", e)