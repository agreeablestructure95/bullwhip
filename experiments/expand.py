"""Turn plan.json into one job per team, mode and slice of the products. A team is one model in every seat, or four names in seat order."""
import json, pathlib
here = pathlib.Path(__file__).parent; models = json.loads((here / "models.json").read_text()); plan = json.loads((here / "plan.json").read_text())
rows = [{"mode": m, "names": ",".join(t), "files": ",".join(models[x] for x in t), "part": f"{k}/{plan['parts']}", "file": f"{'+'.join(t)}.{m}.{k}"} for t in plan["teams"] for m in plan["modes"] if len(t) == 1 or m != "shared" for k in range(plan["parts"])]
if plan.get("only"): rows = [r for r in rows if r["file"] in plan["only"]]      # to repeat slices that crashed
for k, v in {"plan": json.dumps(rows), "set": plan["set"], "id": plan["id"]}.items(): print(f"{k}={v}")
