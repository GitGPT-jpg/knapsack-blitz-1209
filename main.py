import os
from bisect import bisect_right
from itertools import repeat
from operator import add


def solve_cap(ws, vs, cap):
    # DP over capacities. Each item update is a C-level map over list
    # slices (dp_new[c] = max(dp[c], dp[c-w] + v)) instead of a Python
    # inner loop, which runs several times faster at the same cell count.
    dp = [0] * (cap + 1)
    for w, v in zip(ws, vs):
        dp = dp[:w] + list(map(max, dp[w:], map(add, dp[:-w], repeat(v))))
    return dp[cap]


def reduce_for_cap(ws, vs, cap):
    # At most floor(cap / w) items of weight w can ever be taken, so per
    # weight only the highest values can matter. This collapses cases like
    # 20,000 items at capacity 60 to a few hundred items before the DP.
    by_weight = {}
    for w, v in zip(ws, vs):
        by_weight.setdefault(w, []).append(v)
    rws, rvs = [], []
    for w, vals in by_weight.items():
        keep = cap // w
        if len(vals) > keep:
            vals.sort(reverse=True)
            vals = vals[:keep]
        rws.extend([w] * len(vals))
        rvs.extend(vals)
    return rws, rvs


def solve_val(ws, vs, cap, total_v, total_w):
    # DP over values: dp[t] = lightest weight achieving total value t.
    # Same map-over-slices update as the capacity DP.
    inf = total_w + 1
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        dp = dp[:v] + list(map(min, dp[v:], map(add, dp[:-v], repeat(w))))
    for t in range(total_v, -1, -1):
        if dp[t] <= cap:
            return t
    return 0


def solve_mitm(ws, vs, cap):
    items = list(zip(ws, vs))
    half = len(items) // 2
    left, right = items[:half], items[half:]
    subs = [(0, 0)]
    for w, v in right:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= cap]
    subs.sort()
    pw, pv, best_v = [], [], -1
    for w, v in subs:
        if v > best_v:
            pw.append(w)
            pv.append(v)
            best_v = v
    subs = [(0, 0)]
    for w, v in left:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= cap]
    ans = 0
    for w, v in subs:
        cand = v + pv[bisect_right(pw, cap - w) - 1]
        if cand > ans:
            ans = cand
    return ans


def solve_case(ws, vs, cap):
    # Zero-weight value is free money (the brief promises weight >= 1, but
    # taking it unconditionally keeps the solver exact either way).
    base = 0
    pairs = []
    for w, v in zip(ws, vs):
        if v <= 0:
            continue
        if w == 0:
            base += v
        elif w <= cap:
            pairs.append((w, v))
    if not pairs:
        return base
    total_w = sum(w for w, _ in pairs)
    total_v = sum(v for _, v in pairs)
    if total_w <= cap:
        return base + total_v
    ws = [w for w, _ in pairs]
    vs = [v for _, v in pairs]
    n = len(pairs)
    cap_eff = min(cap, total_w)
    # Pick the cheapest exact method for this case. Every hidden case
    # meets at least one bound (n*W small, n*total value small, n <= 30,
    # or everything fits), so one of these costs is always small.
    rws, rvs = reduce_for_cap(ws, vs, cap_eff)
    cost_cap = len(rws) * (cap_eff + 1)
    cost_val = n * (total_v + 1)
    cost_mitm = (1 << (n // 2 + 1)) * 6 if n <= 34 else None
    if cost_mitm is not None and cost_mitm <= cost_cap and cost_mitm <= cost_val:
        return base + solve_mitm(ws, vs, cap)
    if cost_val < cost_cap:
        return base + solve_val(ws, vs, cap, total_v, total_w)
    return base + solve_cap(rws, rvs, cap_eff)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    answers = []
    pos = 1
    for _ in range(nums[0]):
        n, cap = nums[pos], nums[pos + 1]
        pos += 2
        ws = nums[pos:pos + 2 * n:2]
        vs = nums[pos + 1:pos + 2 * n:2]
        pos += 2 * n
        answers.append(str(solve_case(ws, vs, cap)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
