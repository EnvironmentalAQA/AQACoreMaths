"""Assemble mock papers to the 1350 structure (60 marks, 1 hour 30 minutes each).

Paper 1: exactly 60 marks of questions on the compulsory content (9-15 questions, at most two per topic where the bank allows).
Paper 2 (one set per option, 2A / 2B / 2C): about two-thirds of the marks on the option (36 marks) and the rest on the compulsory
content (24 marks), as AQA's Paper 2 applies the option's techniques in contexts that also use the compulsory content.
Each paper is ordered by difficulty.  Reuse across sets is spread evenly (least-used first); sets are reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, OPTIONS, OPTION_NAME, COMPULSORY

def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in COMPULSORY or paper == 2


def pick(pool, target, kmin, kmax, rng, used, min_secs=0, tries=600, maxrep=1):
    """Randomised exact subset-sum (least-used first), keeping only sets that meet the count, repeat and coverage rules."""
    best = None
    for _ in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        if len({sec(q) for q in sel}) < min_secs:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    return sorted(best[1], key=lambda q: (q.d, q.marks, q.id))


def best(pool, target, kmin, kmax, rng, used, min_secs=0, reps=(1, 2, 3)):
    for rep in reps:
        sel = pick(pool, target, kmin, kmax, rng, used, min_secs, maxrep=rep)
        if sel:
            return sel
    return []


def assemble(paper, n, questions, mcqs, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed + (100 * list(OPTIONS).index(option) if option else 0))
    comp = [q for q in questions if sec(q) in COMPULSORY]
    if paper == 1:
        qs = best(comp, 60, 9, 15, rng, used, min_secs=3, reps=(2, 3))
        sections = []
        ok = bool(qs)
    else:
        a = best([q for q in questions if sec(q) == OPTIONS[option]], 36, 5, 9, rng, used, reps=(3, 4))
        b = best(comp, 24, 3, 6, rng, used, min_secs=2, reps=(1, 2))
        qs = sorted(a + b, key=lambda q: (q.d, q.marks, q.id))
        sections = []
        ok = bool(a) and bool(b)
    for x in qs:
        used[x.id] += 1
    marks = sum(q.marks for q in qs)
    tot = marks or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    mid = f"P1-{n:02d}" if paper == 1 else f"P2{option}-{n:02d}"
    return {"id": mid, "paper": paper, "n": n, "questions": qs, "mcqs": [], "marks": marks, "sections": sections, "option": option,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
