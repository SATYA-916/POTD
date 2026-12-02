class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        par = list(range(n))

        def find(x):
            if par[x] != x:
                par[x] = find(par[x])
            return par[x]

        for a, b in pairs:
            x, y = find(a), find(b)
            par[x] = y

        d = {}

        for i in range(n):
            r = find(i)
            d.setdefault(r, []).append(i)

        s = list(s)

        for v in d.values():
            chars = sorted(s[i] for i in v)
            for i, c in zip(sorted(v), chars):
                s[i] = c

        return ''.join(s)