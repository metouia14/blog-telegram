import json, os, time, feedparser, requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CANAL = "@metouia6010"
FLUX = "https://metouia6010.blogspot.com/feeds/posts/default?alt=rss&max-results=500"
FICHIER = "vus.json"

articles = feedparser.parse(FLUX).entries
vus = set(json.load(open(FICHIER))) if os.path.exists(FICHIER) else set()

for a in reversed(articles):
    if a.link not in vus:
        r = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            data={"chat_id": CANAL, "text": f"📰 {a.title}\n{a.link}"},
        )
        r.raise_for_status()
        vus.add(a.link)
        json.dump(sorted(vus), open(FICHIER, "w"))
        time.sleep(4)

json.dump(sorted(vus), open(FICHIER, "w"))
