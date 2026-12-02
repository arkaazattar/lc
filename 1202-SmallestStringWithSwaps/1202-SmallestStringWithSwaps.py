class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        def union(x, y):
            parentx = find(x)
            parenty = find(y)
            if parentx != parenty:
                parent[parenty] = parentx
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        for x, y in pairs:
            union(x, y)

        groupings = {}
        rsp = list(s)

        for i in range(len(s)):
            root = find(i)
            if root not in groupings:
                groupings[root] = []
            groupings[root].append(i)

        for root in groupings.keys():
            indexes = groupings[root]
            char_list = [s[i] for i in indexes]
            char_list.sort()

            for i, char in zip(indexes, char_list):
                rsp[i] = char
        
        return "".join(rsp)
