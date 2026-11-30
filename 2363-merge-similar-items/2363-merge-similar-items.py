class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        Dict = {}
        for i in items1:
            Dict[i[0]] = Dict.get(i[0], 0) + i[1]

        for i in items2:
            Dict[i[0]] = Dict.get(i[0], 0) + i[1]

        ans = []
        for i in Dict:
            ans.append([i, Dict[i]])

        ans.sort()
        return ans