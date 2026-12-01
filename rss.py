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

# Local open-source translation; retain originals on any failure.
try:
    import argostranslate.package as pkg
    import argostranslate.translate as tr
    langs=tr.get_installed_languages()
    if not any(x.code=='ko' for x in langs) or not any(x.code=='en' for x in langs):
        pkg.update_package_index()
        model=next((p for p in pkg.get_available_packages() if p.from_code=='en' and p.to_code=='ko'),None)
        if model is None: raise RuntimeError('English-Korean model unavailable')
        pkg.install_from_path(model.download())
    for item in items:
        try:
            if item.get('title'):
                translated=tr.translate(item['title'],'en','ko')
                if translated and translated!=item['title']: item['title_ko']=translated
        except Exception as e: print('Translation failed:',type(e).__name__)
except Exception as e: print('Translation unavailable:',type(e).__name__,str(e))
pathlib.Path('news.json').write_text(json.dumps(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items),ensure_ascii=False),encoding='utf-8')
