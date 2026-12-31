import urllib.request,json,os
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Referer':'https://finance.sina.com.cn'})
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore')
k=json.loads(get("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol=sh588170&scale=240&ma=no&datalen=800"))
rows=[{'date':r['day'],'open':float(r['open']),'close':float(r['close']),'high':float(r['high']),'low':float(r['low']),'volume':float(r['volume'])} for r in k]
json.dump({'updated':rows[-1]['date'],'rows':rows},open(os.path.join(os.path.dirname(__file__),'..','data.json'),'w'),ensure_ascii=False)
print(rows[-1],len(rows))
