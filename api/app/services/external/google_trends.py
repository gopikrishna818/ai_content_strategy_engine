from pytrends.request import TrendReq

def trending_queries(keyword: str, geo: str = 'IN'):
    pytrends = TrendReq(hl='en-US', tz=330)
    pytrends.build_payload([keyword], geo=geo, timeframe='now 7-d')
    interest = pytrends.interest_over_time()
    related = pytrends.related_queries()
    series = []
    if not interest.empty:
        for idx, row in interest.iterrows():
            series.append({"date": str(idx.date()), "value": int(row[keyword])})
    top = []
    if keyword in related and related[keyword].get('top') is not None:
        df = related[keyword]['top'].head(10)
        for _, r in df.iterrows():
            top.append({"query": r['query'], "value": int(r['value'])})
    return {"series": series, "related": top}
