# made by https://github.com/xottik88

import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
articles = []
for title_tag in soup.find_all("h2", {"data-testid": "card-headline"}):
    title = title_tag.get_text(strip=True)
    parent = title_tag.find_parent("a", {"data-testid": "internal-link"})
    if not parent:
        continue
    link = "https://www.bbc.com" + parent.get("href")
    desc_tag = parent.find("p")
    description = desc_tag.get_text(strip=True) if desc_tag else "Aucune description"
    articles.append({
        "title": title,
        "link": link,
        "description": description
    })

if not articles:
    print("❌ Aucun article trouvé !")
else:
    print("✔️ Articles trouvés :", len(articles))
    for a in articles[:10]:
        print("\n📰", a["title"])
        print("➡️", a["link"])
        print("📌", a["description"])

# made by https://github.com/xottik88