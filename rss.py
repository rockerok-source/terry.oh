import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, pathlib, re
queries=[('시장','미국 증시',None),('경제','미국 연준 금리 경제',None),('지정학','국제 지정학 위험 국제유가',None)]
for ticker in ['AAPL','NVDA','TSLA','MSFT','AMZN','GOOGL','META','SPY','QQQ']:
    queries.append(('종목',ticker+' 미국 주식',ticker))
items=[]
for category,q,ticker in queries:
    try:
        url='https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=ko&gl=KR&ceid=KR:ko'
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=15) as r: root=ET.fromstring(r.read(2000000))
        for x in root.findall('.//item')[:15]:
            title=x.findtext('title'); link=x.findtext('link')
            if title and link and re.search('[가-힣]',title): items.append(dict(category=category,source=x.findtext('source') or 'Google News',title=title,link=link,date=x.findtext('pubDate'),ticker=ticker))
    except Exception as e: print(q,repr(e),flush=True)
if not items: raise SystemExit('No Korean RSS items; previous deployment retained')
pathlib.Path('news.json').write_text(json.dumps(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items),ensure_ascii=False),encoding='utf-8')
print('Korean headlines:',len(items))
