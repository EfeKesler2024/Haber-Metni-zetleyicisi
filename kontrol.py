import requests
from bs4 import BeautifulSoup

API_KEY = ""

def fetch_news_filtered(query="Türkiye", max_results=5):
    news_list = []

    url = "https://gnews.io/api/v4/search"
    params = {
        "q": query,
        "lang": "tr",
        "max": max_results,
        "token": API_KEY
    }

    response = requests.get(url, params=params)
    if response.status_code != 200:
        print("API Hatası:", response.status_code, response.text)
        return news_list

    data = response.json()
    articles = data.get("articles", [])

    # Sabit mesajın başlangıcı
    ignore_prefix = ("Türkiye gündeminden son dakika haberleri",
                     "Hurriyet'in internet haber sitesi",
                     "Hurriyet.com.tr",
                     "Kanuna aykırı ve izinsiz")

    for article in articles[:max_results]:
        title = article.get("title")
        url = article.get("url")

        try:
            page = requests.get(url, timeout=10)
            soup = BeautifulSoup(page.content, "html.parser")
            paragraphs = soup.find_all("p")

            filtered_paragraphs = []
            for p in paragraphs:
                text = p.get_text().strip()
                # Sabit başlangıçlarla başlayan paragrafları atla
                if text.startswith(ignore_prefix):
                    continue
                filtered_paragraphs.append(text)

            content = "\n".join(filtered_paragraphs)
        except:
            content = None

        news_list.append({
            "title": title,
            "content": content
        })

    return news_list

# Kullanım örneği
news = fetch_news_filtered(max_results=5)
print((news[0]))
for i, n in enumerate(news, 1):
    print(f"Haber {i} başlık: {n['title']}")
    print(f"Haber {i} içerik (ilk 300 karakter): {n['content'][:300] if n['content'] else 'Alınamadı'}\n")
