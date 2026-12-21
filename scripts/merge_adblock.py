#!/usr/bin/env python3
"""Merge adblock filter lists, dedupe, write adblock/merged.txt"""
import urllib.request, datetime, pathlib, sys
SOURCES = [
 ("EasyList", "https://easylist-downloads.adblockplus.org/easylist.txt"),
 ("EasyList China", "https://easylist-downloads.adblockplus.org/easylistchina.txt"),
 ("EasyPrivacy", "https://easylist-downloads.adblockplus.org/easyprivacy.txt"),
 ("Adblock Warning Removal List", "https://easylist-downloads.adblockplus.org/antiadblockfilters.txt"),
 ("CJX's Annoyance List", "https://raw.githubusercontent.com/cjx82630/cjxlist/master/cjx-annoyance.txt"),
 ("混合规则精简版", "https://raw.githubusercontent.com/lingeringsound/adblock_auto/main/Rules/adblock_auto_lite.txt"),
]
seen, out, stats = set(), [], []
for name, url in SOURCES:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    text = urllib.request.urlopen(req, timeout=120).read().decode("utf-8", "ignore")
    cnt = new = 0
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("!") or s.startswith("[Adblock"):
            continue
        cnt += 1
        if s not in seen:
            seen.add(s); out.append(s); new += 1
    stats.append((name, cnt, new)); print(name, cnt, "new", new)
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
header = ["[Adblock Plus 2.0]", "! Title: 晚风合并规则",
 f"! Last modified: {now:%Y-%m-%d %H:%M:%S} +0800", "! Expires: 1 day (update frequency)",
 "! Homepage: https://github.com/2186748980/GKD-Merged",
 "! Merged from: " + ", ".join(n for n,_,_ in stats),
 f"! Total Count: {len(out)}", ""]
p = pathlib.Path(__file__).resolve().parent.parent / "adblock" / "merged.txt"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("\n".join(header + out) + "\n", encoding="utf-8")
print("total", len(out), "bytes", p.stat().st_size)
