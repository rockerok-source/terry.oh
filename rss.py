import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, pathlib, re
feeds=[('시장','CNBC','https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100003114'),('경제','Bloomberg','https://feeds.bloomberg.com/economics/news.rss'),('지정학','Bloomberg','https://feeds.bloomberg.com/politics/news.rss'),('시장','Bloomberg','https://feeds.bloomberg.com/markets/news.rss')]
for category,q in [('시장','미국 증시'),('경제','미국 연준 금리'),('지정학','국제 지정학 위험')]:
    feeds.append((category,'Google News 한국어','https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=ko&gl=KR&ceid=KR:ko'))
items=[]
for category,source,url in feeds:
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20) as r: root=ET.fromstring(r.read(2000000))
        for x in root.findall('.//item')[:12]:
            title=x.findtext('title'); link=x.findtext('link')
            if title and link: items.append(dict(category=category,source=source,title=title,link=link,date=x.findtext('pubDate')))
    except Exception as e: print(source,category,repr(e),flush=True)
error=''; translated=0; korean=0; failed=0
try:
    from transformers import MarianMTModel, MarianTokenizer
    model_id='Helsinki-NLP/opus-mt-tc-big-en-ko'
    tokenizer=MarianTokenizer.from_pretrained(model_id)
    model=MarianMTModel.from_pretrained(model_id)
except Exception as e:
    error='번역 모델 로드 실패'; print(repr(e),flush=True); model=None
for item in items:
    if re.search('[가-힣]',item['title']): korean+=1; continue
    try:
        if model is None: raise RuntimeError('model unavailable')
        batch=tokenizer([item['title']],return_tensors='pt',truncation=True,max_length=256)
        result=tokenizer.batch_decode(model.generate(**batch,max_new_tokens=128),skip_special_tokens=True)[0]
        if not re.search('[가-힣]',result): raise ValueError('no Korean output')
        item['title_ko']=result; translated+=1
    except Exception as e: failed+=1; print('Translation failure:',repr(e),flush=True)
print(f'Translated={translated}, Korean originals={korean}, Failed={failed}',flush=True)
if not items: raise SystemExit('No RSS items')
pathlib.Path('news.json').write_text(json.dumps(dict(updated=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items,translated=translated,korean=korean,failed=failed,translation_error=error),ensure_ascii=False),encoding='utf-8')
