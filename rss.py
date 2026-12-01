import urllib.request, xml.etree.ElementTree as ET, json, datetime, pathlib
feeds=[('시장','CNBC','https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100003114'),('경제','Bloomberg','https://feeds.bloomberg.com/economics/news.rss'),('지정학','Bloomberg','https://feeds.bloomberg.com/politics/news.rss'),('시장','Bloomberg','https://feeds.bloomberg.com/markets/news.rss')]
items=[]
for category,source,url in feeds:
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'RevolverRSS/1.0'}),timeout=20) as r: root=ET.fromstring(r.read(2000000))
        for x in root.findall('.//item')[:30]:
            items.append(dict(category=category,source=source,title=x.findtext('title'),link=x.findtext('link'),date=x.findtext('pubDate')))
    except Exception as e: print(source,category,type(e).__name__)
if not items: raise SystemExit('No feeds available; preserve previous snapshot')
pathlib.Path('news.json').write_text(json.dumps(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items),ensure_ascii=False),encoding='utf-8')
