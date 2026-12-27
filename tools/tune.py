"""Pick the tuned rule's four numbers on 40 products that appear nowhere else."""
import itertools, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from bullwhip.chain import SEATS, marks, play, tuned
items = json.loads((pathlib.Path(__file__).parent / "tuning.json").read_text()); best = []
for w, l, c, g in itertools.product((5, 8, 12, 16, 24), (2.5, 3.0, 3.5), (0, .3, .6, 1.0), (.05, .1, .2, .35, .6, 1.0)):
    rule = lambda see: tuned(see, w, l, c, g); m = [marks(play(x["weeks"], {s: rule for s in SEATS}, 40)) for x in items]; best.append((sum(x["cost_per_unit"] for x in m) / len(m), sum(x["swing"] for x in m) / len(m), w, l, c, g))
for row in sorted(best)[:8]: print("cost %.3f  swing %.2f  window %d  wait %.1f  cushion %.1f  step %.2f" % row)
