"""Reproducible literature search log (Crossref + arXiv). Records query strings, date, total hits and the
top-N records screened. Screening decisions are made manually afterwards and recorded in the paper's log file.
"""
import json
import sys
import time
import datetime
import requests

QUERIES = [
    "federated learning phishing email detection",
    "AI-generated phishing email detection large language model",
    "multimodal phishing email detection URL HTML header text",
    "phishing email dataset source bias leakage evaluation",
    "Byzantine-robust secure aggregation federated learning differential privacy",
]
TOP_N = 20


def crossref(q):
    r = requests.get("https://api.crossref.org/works", params={
        "query.bibliographic": q, "rows": TOP_N, "filter": "from-pub-date:2017-01-01,type:journal-article,until-pub-date:2026-12-20",
        "select": "title,DOI,issued,container-title,author"}, timeout=60)
    m = r.json()["message"]
    return m["total-results"], [
        {"title": (i.get("title") or [""])[0], "year": (i.get("issued", {}).get("date-parts") or [[None]])[0][0],
         "venue": (i.get("container-title") or [""])[0], "doi": i.get("DOI")} for i in m["items"]]


def arxiv(q):
    r = requests.get("https://export.arxiv.org/api/query", params={
        "search_query": "all:" + q, "max_results": TOP_N, "sortBy": "relevance"}, timeout=60)
    import re
    total = int(re.search(r"<opensearch:totalResults[^>]*>(\d+)<", r.text).group(1))
    entries = re.findall(r"<entry>(.*?)</entry>", r.text, re.S)
    out = []
    for e in entries:
        out.append({"title": " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split()),
                    "id": re.search(r"<id>(.*?)</id>", e).group(1),
                    "year": re.search(r"<published>(\d{4})", e).group(1)})
    return total, out


log = {"date_run": datetime.date.today().isoformat(), "top_n_per_query": TOP_N, "searches": []}
for q in QUERIES:
    for name, fn in (("crossref", crossref), ("arxiv", arxiv)):
        try:
            total, items = fn(q)
        except Exception as exc:  # record failures honestly
            log["searches"].append({"database": name, "query": q, "error": str(exc)})
            continue
        log["searches"].append({"database": name, "query": q, "total_hits": total, "screened": items})
        time.sleep(3)
out = sys.argv[1]
with open(out, "w", encoding="utf-8") as f:
    json.dump(log, f, indent=1, ensure_ascii=False)
for s in log["searches"]:
    print("##", s["database"], "|", s["query"], "| hits:", s.get("total_hits"), s.get("error", ""))
    for i in s.get("screened", []):
        print("  ", i.get("year"), "|", i["title"][:110], "|", i.get("venue", i.get("id", ""))[:40])
