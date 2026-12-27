"""python -m bullwhip.run --mode quiet --models URL[,URL,URL,URL] --names A[,B,C,D] --set practice --out runs/x.json"""
import argparse, json, pathlib, time
from .chain import SALES, SEATS, marks, play
from .model import Model
from .players import MODES, seat

def main():
    p = argparse.ArgumentParser(); a = p.add_argument; a("--mode", choices=list(MODES), required=True); a("--models", default="http://127.0.0.1:8080/v1"); a("--names", default="local"); a("--set", default="practice"); a("--part", default="0/1"); a("--weeks", type=int, default=40); a("--out", required=True); o = p.parse_args()
    models = [Model(u, n) for u, n in zip(o.models.split(","), o.names.split(","))]; k, n = map(int, o.part.split("/")); path = pathlib.Path(o.out); path.parent.mkdir(parents=True, exist_ok=True); games = []; start = time.time()
    for item in SALES[o.set][k::n]:
        log = []; book = play(item["weeks"], {s: seat(models[i % len(models)], s, o.mode, log) for i, s in enumerate(SEATS)}, o.weeks)
        for s in SEATS: book["seats"][s]["why"] = [x["why"] for x in log if x["seat"] == s]
        games.append({"item": item["name"], "code": item["code"], **marks(book), "book": book}); path.write_text(json.dumps({"mode": o.mode, "names": o.names.split(","), "set": o.set, "games": games}, ensure_ascii=False), "utf8"); print(f"{time.time() - start:6.0f}s  {item['name']:36} {marks(book)}", flush=True)
if __name__ == "__main__": main()
