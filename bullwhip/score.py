"""Raw games to the page's data: python -m bullwhip.score runs/held-out-1 web/data [held-out]"""
import json, pathlib, sys
from .chain import RULES, SALES, SEATS, marks, play
from .players import MODES

def load(folder):
    runs = {}
    for f in sorted(pathlib.Path(folder).glob("*.json")): r = json.loads(f.read_text("utf8")); runs.setdefault((" + ".join(r["names"]), r["mode"]), []).extend(r["games"])
    return runs
mean = lambda xs: sum(xs) / len(xs)
def habits(games):
    """Big orders (1.5 times a normal week or more), how many came with five weeks of goods already in hand or on the way, and seats that settled on one or two order sizes."""
    big = covered = stuck = seats = 0
    for g in games:
        usual = mean(g["book"]["demand"])
        for x in g["book"]["seats"].values():
            o = x["ordered"]; seats += 1; stuck += len(set(o[5:])) <= 2
            for w in range(3, len(o)):
                if o[w] > 1.5 * usual: big += 1; covered += x["stock"][w] - x["owed"][w] + sum(o[w - 3:w]) > 5 * usual
    return {"big": big, "covered": covered, "stuck": stuck, "seats": seats}
def summary(games): return {"games": len(games), **{k: round(mean([g[k] for g in games]), 3) for k in ("cost_per_unit", "swing", "on_time")}, **habits(games), "each": {g["code"]: g["cost_per_unit"] for g in games}}
def slim(book): return {"demand": book["demand"], "seats": {s: {k: v for k, v in x.items() if k != "notes" or any(v)} for s, x in book["seats"].items()}}

def export(folder, to, which="held-out", weeks=40):
    runs = load(folder); to = pathlib.Path(to); to.mkdir(parents=True, exist_ok=True); [f.unlink() for f in to.glob("*.json")]; items = [i for i in SALES[which] if any(g["code"] == i["code"] for gs in runs.values() for g in gs)]; codes = [i["code"] for i in items]
    rules = {k: [{"code": i["code"], **marks(b), "book": b} for i in items for b in [play(i["weeks"], {s: f for s in SEATS}, weeks)]] for k, (_, f) in RULES.items()}; teams = sorted({t for t, _ in runs}, key=lambda t: (t.count("+"), t))
    out = {"set": which, "weeks": weeks, "from": SALES["from"], "items": [{"code": i["code"], "name": i["name"]} for i in items], "teams": teams, "modes": {m: MODES[m] for m in MODES if any(k[1] == m for k in runs)}, "table": {t: {m: summary(runs[t, m]) for m in MODES if (t, m) in runs} for t in teams}, "rules": {k: {"title": RULES[k][0], **summary(g)} for k, g in rules.items()}}
    files = {**{f"{teams.index(t)}-{m}": g for (t, m), g in runs.items()}, **{f"rule-{k}": g for k, g in rules.items()}}
    for name, games in files.items(): by = {g["code"]: g for g in games}; (to / f"{name}.json").write_text(json.dumps([{**{k: by[c][k] for k in ("cost_per_unit", "swing", "on_time")}, **slim(by[c]["book"])} if c in by else None for c in codes], ensure_ascii=False, separators=(",", ":")), "utf8")
    words = pathlib.Path(__file__).parent / "page.json"; out.update(json.loads(words.read_text("utf8")) if words.exists() else {})      # the text on the page
    (to / "results.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), "utf8"); return out
if __name__ == "__main__":
    o = export(*sys.argv[1:4])
    for t, r in o["table"].items():
        for m, x in r.items(): print(f"{t:40} {m:7}", {k: v for k, v in x.items() if k != "each"})
    for k, x in o["rules"].items(): print(f"{x['title']:48}", {k: v for k, v in x.items() if k not in ("each", "title")})
