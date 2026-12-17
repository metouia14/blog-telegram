import json, os, feedparser, requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CANAL = "@metouia6010"
FLUX = "https://metouia6010.blogspot.com/feeds/posts/default?alt=rss"
FICHIER = "vus.json"

articles = feedparser.parse(FLUX).entries
premier = not os.path.exists(FICHIER)
vus = set() if premier else set(json.load(open(FICHIER)))

if premier:  # premier passage : on mémorise sans publier
    vus = {a.link for a in articles}
else:
    for a in reversed(articles):
        if a.link not in vus:
            r = requests.post(
                f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                data={"chat_id": CANAL, "text": f"📰 {a.title}\n{a.link}"},
            )
            r.raise_for_status()
            vus.add(a.link)

json.dump(sorted(vus), open(FICHIER, "w"))
