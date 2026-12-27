import json
import pytest
from bullwhip.chain import *
from bullwhip.players import MODES, seat

steady = [100] * 48
def table(f): return {s: f for s in SEATS}

def test_steady_demand_and_steady_orders_change_nothing():
    b = play(steady, table(echo)); assert all(x == 200 for s in b["seats"].values() for x in s["stock"]) and all(x == 0 for s in b["seats"].values() for x in s["owed"]) and marks(b)["on_time"] == 1
@pytest.mark.parametrize("name", list(RULES))
def test_goods_are_never_made_up_or_lost(name):
    for item in SALES["practice"] + SALES["held-out"]:
        d = item["weeks"]; b = play(d, table(RULES[name][1])); u = b["usual"]
        for i, s in enumerate(SEATS):
            x = b["seats"][s]; asked = b["demand"] if i == 0 else [u] + b["seats"][SEATS[i - 1]]["ordered"][:-1]
            sent = [a - (now - before) for a, now, before in zip(asked, x["owed"], [0] + x["owed"])]; assert min(sent) >= 0
            came = [now - before + out for now, before, out in zip(x["stock"], [u * 2] + x["stock"], sent)]
            up = b["seats"][SEATS[i + 1]] if i < 3 else None
            shipped = [a - (n - p) for a, n, p in zip([u] + x["ordered"][:-1], up["owed"], [0] + up["owed"])] if up else [u] + x["ordered"][:-1]
            assert came == [u, u] + shipped[:-2], (s, name)
def test_an_order_takes_three_weeks_to_arrive():
    seen = []
    def shop(see): seen.append(see["got"][-1]); return (500 if see["week"] == 5 else 100), ""
    play(steady, {**table(echo), "shop": shop, "warehouse": lambda s: (100, "")}, 12); assert seen[:8] == [100] * 8 and seen[8] == 100 + 200       # the warehouse only had 300 to send
def test_costs():
    b = play([10] * 8 + [10, 50], table(lambda s: (10, ""))); assert b["seats"]["shop"]["stock"] == [20, 0] and b["seats"]["shop"]["owed"] == [0, 20] and b["seats"]["shop"]["cost"] == 30.0
def test_what_is_on_order_is_counted_right():
    def check(see): assert see["on_order"] == sum(see["ordered"]) - sum(see["got"]) >= 0; return tuned(see)
    play(SALES["practice"][0]["weeks"], table(check))
def test_people_swing_more_than_the_tuned_rule():
    t, p = ([marks(play(x["weeks"], table(f))) for x in SALES["held-out"]] for f in (tuned, person)); assert sum(m["swing"] for m in p) > 2 * sum(m["swing"] for m in t)
class Fake:
    def __init__(self, text): self.text, self.seen = text, []
    def chat(self, messages, tools=None, seed=0, limit=0, schema=None): self.seen.append(messages[-1]["content"]); return {"content": self.text}
@pytest.mark.parametrize("mode", list(MODES))
def test_seats_see_only_what_the_mode_allows(mode):
    f = Fake(json.dumps({"why": "steady", "order": 100, "message": "Expect more in week 9"})); log = []; b = play(steady, {s: seat(f, s, mode, log) for s in SEATS}, 4); text = "\n".join(f.seen)
    assert ("actually bought" in text) == (mode == "shared") and ("Expect more" in text) == (mode == "talk") and len(log) == 16
def test_a_useless_answer_repeats_the_last_order(): log = []; b = play(steady, {s: seat(Fake("no idea"), s, "quiet", log) for s in SEATS}, 3); assert b["seats"]["shop"]["ordered"] == [100] * 3
