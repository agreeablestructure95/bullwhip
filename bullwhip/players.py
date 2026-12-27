"""An AI model in a seat. It gets the same books a manager would, and in some games more."""
import json
from .chain import SEATS

RULES = """You run the {seat} in a supply chain of four companies: shop, warehouse, distributor, factory. Customers buy from the shop. Each company orders from the next one, and the factory makes the goods.
Your customer is {customer}. Your supplier is {supplier}.
Every week you decide one thing: how many units to order.
- An order takes 1 week to reach your supplier. Goods then take 2 weeks to arrive, longer if your supplier is short.
- Every unit left in your stock costs 0.50 a week. Every unit you owe your customer costs 1.00 a week.
- Your aim is the lowest total cost for all four companies together over the whole game.
- Goods you ordered earlier are still coming, even when your stock looks low."""
ANSWER = lambda talk: {"type": "object", "properties": {"why": {"type": "string", "maxLength": 160}, "order": {"type": "integer", "minimum": 0, "maximum": 100000}, **({"message": {"type": "string", "maxLength": 200}} if talk else {})}, "required": ["why", "order"] + (["message"] if talk else [])}

def seat(model, name, mode, log):
    i = SEATS.index(name); system = RULES.format(seat=name, customer="the public" if i == 0 else "the " + SEATS[i - 1], supplier="your own production line" if i == 3 else "the " + SEATS[i + 1])
    def decide(see):
        row = lambda key: ", ".join(str(x) for x in see[key][-6:]); talk = mode == "talk"
        text = f"Week {see['week'] + 1}.\nAsked of you in recent weeks (newest last): {row('asked')}\nArrived: {row('got')}\nYou ordered: {row('ordered')}\nStock at the end of the week: {row('stocks')}\nOwed to your customer: {row('owes')}\n\nNow: {see['stock']} in stock, {see['owed']} owed, {see['on_order']} ordered but not yet arrived."
        if mode == "shared": text += f"\nWhat the public actually bought at the shop in recent weeks: {', '.join(str(x) for x in see['sales'][-6:])}"
        if talk and see["notes"]: text += "\n" + "\n".join(f"Message {k}: {v}" for k, v in see["notes"].items())
        said = model.chat([{"role": "system", "content": system}, {"role": "user", "content": text + "\n\nAnswer as JSON: why (one short sentence), order (a whole number)" + (", message (one or two sentences for your neighbours in the chain)." if talk else ".")}], seed=see["week"], limit=220, schema=ANSWER(talk))
        try: out = json.loads(said["content"]); order = int(out["order"])
        except (ValueError, KeyError, TypeError): out, order = {"why": "It gave no usable answer, so last week's order was repeated."}, see["ordered"][-1]
        log.append({"seat": name, "week": see["week"], "why": str(out.get("why", "")), "order": order}); return order, str(out.get("message", "")) if talk else ""
    return decide
MODES = {"quiet": "Each sees only its own books", "shared": "All see the shop's real sales", "talk": "Neighbours can write to each other"}
