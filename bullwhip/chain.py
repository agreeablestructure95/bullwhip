"""Four companies in a row: shop, warehouse, distributor, factory. Each sees only its own books and decides one number a week: how much to order.

An order takes a week to reach the supplier and goods take two weeks to arrive. A unit in stock costs 0.50 a week and a unit
owed to a customer costs 1.00, as in the MIT beer game this is built on.
"""
import json, pathlib
from dataclasses import dataclass, field

SEATS = ("shop", "warehouse", "distributor", "factory"); TRAVEL, HOLD, OWE = 2, .5, 1.0; WARMUP = 8     # weeks of history each seat starts with
SALES = json.loads((pathlib.Path(__file__).parent / "sales.json").read_text())

@dataclass
class Seat:
    name: str; stock: int; coming: list; owed: int = 0; asked: list = field(default_factory=list); got: list = field(default_factory=list); shipped: list = field(default_factory=list); ordered: list = field(default_factory=list); stocks: list = field(default_factory=list); owes: list = field(default_factory=list); cost: float = 0.0
    def on_order(self): return sum(self.ordered) - sum(self.got)        # everything ordered and not yet received, wherever it is

def play(sales, seats, weeks=None):
    """`seats` maps each seat to a function (what it can see) -> (order, note). Returns the full books."""
    history, live = sales[:WARMUP], sales[WARMUP:][:weeks]; usual = max(1, round(sum(history) / len(history)))
    chain = [Seat(n, usual * 2, [usual] * TRAVEL, asked=[usual] * 3, got=[usual] * 3, shipped=[usual] * 3, ordered=[usual] * (3 + TRAVEL + 1), stocks=[usual * 2] * 3, owes=[0] * 3) for n in SEATS]; mail = {n: usual for n in SEATS}; notes = {n: "" for n in SEATS}; said = {n: [] for n in SEATS}
    for week, demand in enumerate(live):
        moving = {}
        for s in chain:                                                     # goods arrive
            got = s.coming.pop(0); s.stock += got; s.got.append(got)
        for i, s in enumerate(chain):                                       # last week's orders are opened and filled
            want = demand if i == 0 else mail[chain[i - 1].name]; s.asked.append(want); send = min(s.stock, want + s.owed); s.owed += want - send; s.stock -= send; s.shipped.append(send); moving[i] = send
            s.stocks.append(s.stock); s.owes.append(s.owed); s.cost += HOLD * s.stock + OWE * s.owed
        fresh = {}
        for i, s in enumerate(chain):                                       # everyone decides at the same moment
            near = {"from the " + chain[j].name: notes[chain[j].name] for j in (i - 1, i + 1) if 0 <= j < 4 and notes[chain[j].name]}
            order, note = seats[s.name]({"seat": s.name, "week": week, "usual": usual, "stock": s.stock, "owed": s.owed, "on_order": s.on_order(), "asked": s.asked, "got": s.got, "ordered": s.ordered, "stocks": s.stocks, "owes": s.owes, "sales": history[-3:] + live[:week + 1], "notes": near})
            order = max(0, min(int(order), usual * 40)); fresh[s.name] = order; said[s.name].append(note)
        for i, s in enumerate(chain): s.ordered.append(fresh[s.name]); (chain[i - 1].coming.append(moving[i]) if i else None)
        chain[-1].coming.append(mail["factory"]); mail = fresh; notes = {n: said[n][-1] for n in SEATS}  # the factory makes what it ordered from itself a week ago
    cut = lambda xs: xs[-len(live):]
    return {"demand": live, "usual": usual, "cost": round(sum(s.cost for s in chain), 1), "seats": {s.name: {"ordered": cut(s.ordered), "stock": cut(s.stocks), "owed": cut(s.owes), "cost": round(s.cost, 1), "notes": said[s.name]} for s in chain}}

def spread(xs): m = sum(xs) / len(xs); return sum((x - m) ** 2 for x in xs) / len(xs)
def marks(book):
    """Cost per unit customers asked for, how much the swings grew by the factory, and the share of demand met on time at the shop."""
    d, shop = book["demand"], book["seats"]["shop"]; late = sum(max(0, now - before) for before, now in zip([0] + shop["owed"], shop["owed"]))
    return {"cost_per_unit": round(book["cost"] / sum(d), 3), "swing": round(spread(book["seats"]["factory"]["ordered"]) / max(1e-9, spread(d)), 2), "on_time": round(1 - min(1, late / sum(d)), 3)}

# ---- players that are not AI -----------------------------------------------------------------
def forecast(see, n=5): xs = see["asked"][-n:]; return sum(xs) / len(xs)
def tuned(see, window=24, wait=3.5, cushion=.3, step=.6):
    """Aim for enough to cover the wait plus a cushion, but close only part of the gap each week. The four numbers were
    chosen on 40 other products from the same shop (tools/tune.py), never on the ones used for results."""
    f = forecast(see, window); target = f * (wait + cushion); return round(f + step * (target - (see["stock"] - see["owed"] + see["on_order"]))), ""
def person(see):
    """How real people ordered in Sterman's 1989 experiments, using his average player: they half-forget the goods already on the way."""
    f = forecast(see, 5); return round(f + .26 * (4.25 * see["usual"] - (see["stock"] - see["owed"]) - .34 * see["on_order"])), ""
def echo(see): return see["asked"][-1], ""          # pass on exactly what was asked for
RULES = {"tuned": ("A tuned rule", tuned), "person": ("The average person", person), "echo": ("Pass it on", echo)}
