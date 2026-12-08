"""Dependency-free reference engine. Evaluations are supplied by callers, not invented."""
import argparse
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def resolve(profiles, registry=None, catalog=None):
    registry = registry if registry is not None else load(ROOT / "profiles/registry.json")["profiles"]
    catalog = catalog if catalog is not None else load(ROOT / "rules/catalog.json")["rules"]
    done, active, ordered = set(), set(), []
    def visit(p):
        if p in active or p not in registry:
            raise ValueError("Unknown profile or cycle: " + p)
        if p in done:
            return
        active.add(p)
        for parent in registry[p]["extends"]:
            visit(parent)
        active.remove(p)
        done.add(p)
        ordered.append(p)
    for p in ["core", *profiles]:
        visit(p)
    ids = [r["id"] for r in catalog]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate rule IDs")
    return [r for r in catalog if r["profile"] in done]

def route(task, extra_profiles=()):
    config = load(ROOT / "profiles/routes.json")
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task must be a nonempty string")
    requested = task
    task = task if task in config["routes"] else config["fallback"]
    selected = config["routes"][task]
    profiles = list(dict.fromkeys([*selected["profiles"], *extra_profiles]))
    return {"route": task, "requested_task": requested, "fallback": task != requested, "revision": config["revision"], "profiles": profiles,
            "read": [*config["shared"], *selected["skills"]],
            "rules": resolve(profiles)}

def gate(rules, findings):
    results = []
    for rule in rules:
        f = findings.get(rule["id"], {})
        status = f.get("status", "unknown")
        if status not in {"pass", "fail", "unknown", "not-applicable"}:
            raise ValueError("Invalid status")
        if status in {"pass", "fail"} and not f.get("evidence"):
            status = "unknown"
        if status == "not-applicable" and not f.get("rationale"):
            status = "unknown"
        if rule["level"] == "MUST" and status == "pass" and f.get("method") not in {"test", "source", "human", "inspection"}:
            status = "unknown"
        results.append({"id": rule["id"], "revision": rule["revision"], "level": rule["level"], "status": status, "finding": f})
    return {"eligible": all(x["status"] in {"pass","not-applicable"} for x in results if x["level"] == "MUST"), "results": results}

def plan(axes, budget=3, seed=None, strategy="independent"):
    if not 1 <= budget <= 5 or strategy not in {"direct","independent","verbalized","archive"}:
        raise ValueError("Invalid exploration settings")
    rng = random.Random(seed)
    if strategy == "direct":
        budget = 1
    orders = {}
    for axis, values in sorted(axes.items()):
        if not values or len(set(values)) != len(values):
            raise ValueError("Axes must contain distinct options")
        orders[axis] = list(values)
        rng.shuffle(orders[axis])
    prompts = []
    seen = set()
    for i in range(budget):
        choices = {k: v[i % len(v)] for k,v in orders.items()}
        key = tuple(choices.items())
        if key in seen:
            continue
        seen.add(key)
        prompts.append({"id": str(i+1), "directions": choices, "instruction": "Develop a feasible concept independently from other drafts. Respect the brief and mandatory constraints."})
    return {"strategy": strategy, "seed": seed, "candidates": prompts, "verbalized_instruction": "Propose distinct feasible concepts with estimated relative probabilities. Estimates are not calibrated confidence." if strategy == "verbalized" else None}

def score(c):
    q = c["quality"]
    if not isinstance(q,(int,float)) or not math.isfinite(q) or not 0 <= q <= 1:
        raise ValueError("Quality must be finite and between 0 and 1")
    return q

def select(candidates, rules, strategy="independent", seed=None, tolerance=0.0, axes=()):
    if strategy not in {"direct","independent","verbalized","archive"} or not 0 <= tolerance <= 0.05:
        raise ValueError("Invalid strategy or tolerance")
    if len({c["id"] for c in candidates}) != len(candidates):
        raise ValueError("Duplicate candidate IDs")
    rng = random.Random(seed)
    eligible = []
    for c in candidates:
        score(c)
        if gate(rules,c.get("findings",{}))["eligible"]:
            eligible.append(c)
    archive = {}
    if strategy == "archive":
        if not axes:
            raise ValueError("Archive requires task-specific descriptor axes")
        for c in eligible:
            cell = tuple(c["descriptors"][a] for a in axes)
            if cell not in archive or (score(c),c["id"]) > (score(archive[cell]),archive[cell]["id"]):
                archive[cell] = c
        pool = list(archive.values())
    else:
        pool = eligible
    chosen = None
    if pool:
        best = max(map(score,pool))
        tied = sorted([c for c in pool if score(c) >= best-tolerance],key=lambda c:c["id"])
        if strategy == "verbalized":
            weights = [c["probability"] for c in tied]
            if any(not isinstance(w,(int,float)) or not math.isfinite(w) or not 0 <= w <= 1 for w in weights) or sum(weights)<=0:
                raise ValueError("Invalid relative probability estimates")
            chosen = rng.choices(tied,weights=weights,k=1)[0]
        else:
            chosen = rng.choice(tied)
    return {"selected": chosen["id"] if chosen else None, "eligible": len(eligible), "total": len(candidates), "archive": [{"cell":list(k),"id":v["id"]} for k,v in sorted(archive.items())], "seed":seed, "strategy":strategy, "tolerance":tolerance}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["route","resolve","plan","gate","select"])
    p.add_argument("input", help="JSON input file")
    args = p.parse_args()
    d = load(args.input)
    if args.action == "route":
        out = route(**d)
    elif args.action == "resolve":
        out = resolve(d["profiles"])
    elif args.action == "plan":
        out = plan(**d)
    elif args.action == "gate":
        out = gate(resolve(d["profiles"]),d["findings"])
    else:
        rules = resolve(d.pop("profiles"))
        out = select(rules=rules,**d)
    print(json.dumps(out,indent=2,allow_nan=False))

if __name__ == "__main__":
    main()
