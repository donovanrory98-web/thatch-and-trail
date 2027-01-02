
import json, re, html, collections
from concurrent.futures import ThreadPoolExecutor
ACCTS = {"gmail_tret-talbot": None, "gmail_falter-loral": "Thatch & Trail", "gmail_toned-neer": "Aisle & Acre", "gmail_strany-bena": "Wattwell"}
ALIAS = {"thatchandtrail.com": "Thatch & Trail", "aisleandacre.co.uk": "Aisle & Acre", "wattwell.co.uk": "Wattwell",
         "pawsfold.co.uk": "Pawsfold", "sweepandstove.co.uk": "Sweep & Stove", "castandcreel.co.uk": "Cast & Creel"}
OWN = re.compile(r"rory@|thatchandtrail@gmail|aisleandacre@gmail|wattwellguide@gmail|mailer-daemon|postmaster|noreply|no-reply|notifications@|supermetrics|composio|google\.com|ahrefs|netlify|github|nominet|ionos|anthropic", re.I)
def fetch(acct, q):
    out, tok = [], None
    for _ in range(30):
        args = {"query": q, "max_results": 500, "include_payload": False, "verbose": False}
        if tok: args["page_token"] = tok
        r, e = run_composio_tool("GMAIL_FETCH_EMAILS", args, account=acct)
        if e: print(acct, e); break
        d = r.get("data", r)
        out += d.get("messages", [])
        tok = d.get("nextPageToken")
        if not tok: break
    return out
def addr(s):
    m = re.search(r"([\w.+-]+@[\w.-]+\.\w+)", s or ""); return m.group(1).lower() if m else ""
def site_of(acct, sender, subject):
    a = addr(sender); dom = a.split("@")[-1]
    if dom in ALIAS: return ALIAS[dom]
    return ACCTS.get(acct) or "Thatch & Trail"
def name_of(subj, to):
    s = re.sub(r"^(re|fw|fwd)\s*:\s*", "", subj or "", flags=re.I).strip()
    for p in [r"^What.s going on at (.+?)\?$", r"^(.+?), how.s the season going\?$", r"^Visiting (.+?)(?:\s+[–-]\s+Thatch.*)?$", r"^Quick question about (.+)$", r"^Listing (.+?) on Pawsfold$",
              r"^A free listing for (.+?) on .+$", r"^A free, checked listing for (.+?) on .+$", r"^(.+?) is now estate-verified", r"^Your open day on Aisle"]:
        m = re.match(p, s, re.I)
        if m and m.groups(): return m.group(1).strip()
    return to.split("@")[-1]
def kind_of(subj, to):
    s = (subj or "").lower(); d = to.split("@")[-1]
    if re.search(r"\.gov\.(uk|wales)$|council|fire", d) or "council" in s: return "Council"
    if re.search(r"visit|tourism|bid\.|crp|nationallandscape|-nl\.|conservancy|nationalpark", d): return "Tourism / rail"
    if re.search(r"you can visit in|free guide to|for your guests|by train", s): return "Link ask"
    return "Business"
def build():
    sent, inb = [], []
    def job(a):
        s = fetch(a, "in:sent after:2026/10/01")
        i = fetch(a, "-in:sent -in:drafts after:2026/10/01")
        return a, s, i
    with ThreadPoolExecutor(4) as ex:
        for a, s, i in ex.map(job, ACCTS):
            sent += [(a, m) for m in s]; inb += [(a, m) for m in i]
    rows = {}
    for a, m in sent:
        subj = m.get("subject") or ""
        if subj.startswith("[") or "desk]" in subj: continue
        to = addr(m.get("to"))
        if not to or OWN.search(to): continue
        site = site_of(a, m.get("sender"), subj)
        FREE=("gmail.com","googlemail.com","hotmail.com","hotmail.co.uk","outlook.com","btinternet.com","yahoo.co.uk","yahoo.com","icloud.com","live.co.uk","aol.com")
        key = (site, to if to.split("@")[-1] in FREE else to.split("@")[-1])
        ts = (m.get("messageTimestamp") or "")[:10]
        r = rows.setdefault(key, {"site": site, "business": name_of(subj, to), "email": to, "type": kind_of(subj, to),
                                  "first": ts, "last": ts, "sent": 0, "ids": set(), "threads": set()})
        if m.get("messageId") in r["ids"]: continue
        r["ids"].add(m.get("messageId")); r["threads"].add(m.get("threadId"))
        r["sent"] += 1; r["first"] = min(r["first"], ts); r["last"] = max(r["last"], ts)
        if r["business"] == to.split("@")[-1]: r["business"] = name_of(subj, to)
    bydom = collections.defaultdict(list)
    for a, m in inb:
        frm = addr(m.get("sender"))
        if not frm or OWN.search(m.get("sender") or ""): continue
        bydom[frm.split("@")[-1]].append(m); bydom[frm].append(m)
    replies = []
    for key, r in rows.items():
        ms = list({m.get("messageId"): m for m in bydom.get(key[1], [])}.values())
        if not ms and r["email"].split("@")[-1] in ("gmail.com", "hotmail.com", "outlook.com", "btinternet.com", "yahoo.co.uk"):
            ms = []
        ms.sort(key=lambda m: m.get("messageTimestamp") or "")
        r["n_replies"] = len(ms)
        r["last_reply"] = (ms[-1].get("messageTimestamp") or "")[:10] if ms else ""
        r["reply_text"] = " || ".join(html.unescape(m.get("preview", {}).get("body") or "")[:220] for m in ms[-3:])
        if ms: replies.append(key)
    return rows, replies
def classify(rows, replies):
    keys = list(replies)
    for i in range(0, len(keys), 40):
        batch = keys[i:i+40]
        items = [{"id": j, "business": rows[k]["business"], "reply": rows[k]["reply_text"][:600]} for j, k in enumerate(batch)]
        q = ("Classify each business's replies to a free directory's outreach. For each item return JSON {\"id\":int,\"response\":one of "
             "\"Warm\",\"Neutral\",\"Cold\",\"Opt-out\",\"Auto-reply only\",\"Bounce\",\"Link agreed\",\"Call or visit offered\","
             "\"info\": one short plain sentence (max 25 words) of what they said or the facts they gave, no dashes}. "
             "Warm = positive or helpful; Cold = negative or disinterested; Opt-out = asks not to be listed or contacted. "
             "Return only a JSON list. Items: " + json.dumps(items))
        out, e = invoke_llm(q)
        try:
            res = json.loads(re.search(r"\[.*\]", out, re.S).group(0))
            for x in res:
                k = batch[int(x["id"])]; rows[k]["response"] = x.get("response", ""); rows[k]["info"] = x.get("info", "")
        except Exception as ex:
            print("classify fail", i, e, str(ex)[:100])
    for r in rows.values():
        r.setdefault("response", "No reply"); r.setdefault("info", "")
    return rows
def run(path="/mnt/files/tracker/tracker.json"):
    rows, replies = build()
    rows = classify(rows, replies)
    out = collections.defaultdict(list)
    for r in sorted(rows.values(), key=lambda r: (r["site"], r["last"]), reverse=False):
        out[r["site"]].append([r["business"], r["email"], r["type"], r["first"], r["last"], r["sent"], r["response"],
                               r.get("last_reply", ""), r.get("info", "")])
    json.dump(out, open(path, "w"))
    return {k: len(v) for k, v in out.items()}

def tidy(rows):
    for r in rows.values():
        t=(r.get("info") or "")
        if r.get("response")=="Link agreed" and not re.search(r"\blink|badge", t, re.I): r["response"]="Warm"
        if re.search(r"not looking to be|don.t want to be|do not want to be|remove us|take us off|not to be (listed|included|contacted)|no more directories|additional directories|not relevant for them", t, re.I): r["response"]="Opt-out"
    return rows
def to_sheet_json(rows, path="/mnt/files/tracker/tracker.json"):
    out = collections.defaultdict(list)
    for r in sorted(rows.values(), key=lambda r: r["first"]):
        out[r["site"]].append([r["business"], r["email"], r["type"], r["first"], r["last"], r["sent"], r.get("response","No reply"),
                               r.get("last_reply",""), (r.get("info") or "").replace("\u2014",",").replace("\u2013",",")])
    json.dump(out, open(path,"w")); return {k: len(v) for k, v in out.items()}

def daily(base="/mnt/files/tracker/"):
    """Rebuild, classify only new or changed replies, return the rows that changed since the last run."""
    import os
    prev = json.load(open(base+"tracker.json")) if os.path.exists(base+"tracker.json") else {}
    cache = json.load(open(base+"classified.json")) if os.path.exists(base+"classified.json") else {}
    rows, replies = build()
    todo = []
    for k, r in rows.items():
        c = cache.get(f"{k[0]}|{k[1]}")
        if c and c.get("n") == r.get("n_replies", 0) and c.get("response"):
            r["response"], r["info"] = c["response"], c.get("info", "")
        elif r.get("n_replies"):
            todo.append(k)
    from concurrent.futures import ThreadPoolExecutor
    def cls(batch):
        items=[{"id":j,"business":rows[k]["business"],"reply":rows[k]["reply_text"][:500]} for j,k in enumerate(batch)]
        q=("Classify each business's replies to a free UK directory's outreach emails. For each item return JSON {\"id\":int,\"response\":one of "
           "\"Warm\",\"Neutral\",\"Cold\",\"Opt-out\",\"Auto-reply only\",\"Link agreed\",\"Call or visit offered\","
           "\"info\":one short plain sentence, max 25 words, of what they said or facts they gave, no dashes}. "
           "Warm = positive or helpful. Link agreed = they say they will add or have added a link or badge to their website. "
           "Cold = negative or uninterested. Opt-out = asks not to be listed or contacted. "
           "Auto-reply only = only automatic or out of office replies. Return only a JSON list. Items: "+json.dumps(items))
        out,e=invoke_llm(q)
        try: return batch, json.loads(re.search(r"\[.*\]",out,re.S).group(0))
        except Exception: return batch, []
    with ThreadPoolExecutor(6) as ex:
        for batch,res in ex.map(cls,[todo[i:i+40] for i in range(0,len(todo),40)]):
            for x in res:
                try:
                    k=batch[int(x["id"])]; rows[k]["response"]=x.get("response",""); rows[k]["info"]=x.get("info","")
                except Exception: pass
    for r in rows.values():
        r.setdefault("response","No reply"); r.setdefault("info","")
    tidy(rows)
    json.dump({f"{k[0]}|{k[1]}":{"response":v["response"],"info":v["info"],"n":v.get("n_replies",0)} for k,v in rows.items()},open(base+"classified.json","w"))
    old = {(s, r[1]): r for s, rs in prev.items() for r in rs}
    to_sheet_json(rows, base+"tracker.json")
    new = json.load(open(base+"tracker.json"))
    delta = {}
    for s, rs in new.items():
        ch = [r for r in rs if old.get((s, r[1])) != r]
        if ch: delta[s] = ch
    json.dump(delta, open(base+"delta.json","w"))
    return {s: len(v) for s, v in delta.items()}
