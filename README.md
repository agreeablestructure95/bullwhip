# Bullwhip

**Four AI models run a supply chain together. A small change in the shop becomes chaos at the factory.**

**[Watch the games](https://agreeablestructure95.github.io/bullwhip/)**

![One game, week by week](docs/page.jpg)

A shop, a warehouse, a distributor and a factory each decide once a week how much to order from the next. Nobody sees the whole chain, and goods take three weeks to arrive. People are known to panic and over-order here, and the swings grow at every step. That is the bullwhip effect. Do AI models do better?

## No. A one-line rule beats all of them.

| Who runs the chain | What they can see | Cost per item | Swing | On time |
|---|---|---|---|---|
| **A tuned rule** | no AI | **3.63** | 1.7× | 97% |
| **Pass it on** | no AI | **4.10** | 0.8× | 96% |
| **The average person** | no AI | **7.39** | 5.9× | 100% |
| Granite 4.2 3B | neighbours can write to each other | 8.54 | 0.1× | 81% |
| Granite 4.2 3B | each sees only its own books | 9.57 | 0.8× | 73% |
| Granite 4.2 3B | all see the shop's real sales | 15.02 | 2.3× | 85% |
| Three different models | neighbours can write to each other | 22.34 | 9.4× | 89% |
| Qwen3.5 4B | neighbours can write to each other | 42.20 | 894× | 80% |
| Gemma 4 E4B | all see the shop's real sales | 45.90 | 493× | 99% |
| Gemma 4 E4B | each sees only its own books | 50.84 | 361× | 98% |
| Gemma 4 E4B | neighbours can write to each other | 60.08 | 492× | 98% |
| Three different models | each sees only its own books | 61.07 | 8.1× | 70% |
| Qwen3.5 4B | all see the shop's real sales | 92.94 | 1,363× | 76% |
| Qwen3.5 4B | each sees only its own books | 118.42 | 1,681× | 74% |

*Cost per item* is storage and lateness across all four companies, divided by what customers wanted. *Swing* is how much more the factory's orders vary than customer demand does. "The average person" is a formula fitted to real players by [Sterman (1989)](https://doi.org/10.1287/mnsc.35.3.321), not people playing here.

- **They order again what is already on its way.** Of 2,442 big orders, 1,499 came with five weeks of goods already in stock or coming.
- **Messages helped the worst teams.** Qwen's cost fell from 118.42 to 42.20, on all 6 products. Gemma's rose.
- **Sharing the real sales, the textbook fix, didn't rescue anyone.**
- **The cheapest AI team hardly reacts.** Granite picks an order size and sticks to it, and 19% of its deliveries are late.

## How it is measured

- **Demand is real:** 40 weeks of sales of 6 products from the [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) data.
- **Every player gets the same facts**, in plain words, including that earlier orders are still coming.
- **Tuning used other products:** 40 for the rule, a separate practice set for the prompts. The 6 here were played once. Eight were planned; two were cut to save time, before any AI had played them.
- **All models are open** and ran on GitHub's free machines with [llama.cpp](https://github.com/ggml-org/llama.cpp). Raw games are on the [`runs`](https://github.com/agreeablestructure95/bullwhip/tree/runs) branch.

**Limits.** Small models, 6 products, one game each. Costs vary a lot between products, so small differences between teams mean little.

## Run it

```sh
python -m bullwhip.run --help                          # needs a server that speaks the OpenAI chat format
python -m bullwhip.score runs/held-out-1 web/data      # numbers and games for the page
python tools/tune.py                                   # how the tuned rule was chosen
python -m pytest
python -m http.server -d web
```

```
bullwhip/chain.py    the four companies, the costs and the rules without AI
bullwhip/players.py  an AI model in a seat
bullwhip/score.py    from raw games to the page
```

Code: MIT. Sales: UCI Online Retail (Chen, 2015), CC BY 4.0. Typefaces: Big Shoulders and Libre Franklin, SIL Open Font License.

Built by [Siddharth T. Selvan](https://agreeablestructure95.github.io/), with Claude as a coding assistant.
