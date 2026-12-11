import os

def main():
    d = '/input'
    name = os.listdir(d)[0]
    nums = list(map(int, open(d + '/' + name, 'rb').read().split()))
    n = nums[0]
    # Triples (u, v, w) starting at index 2; loops (u == v) can never join
    # the tree, so drop them before sorting to shrink the sort.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = sorted(
        (w, u, v) for w, u, v in zip(ws, us, vs) if u != v
    )
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(str(ans) + '\n')

main()
