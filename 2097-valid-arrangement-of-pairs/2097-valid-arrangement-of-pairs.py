class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]
        for i in outdegree:
            if outdegree[i] - indegree[i] == 1:
                start = i
                break

        stack = [start]
        path = []
        while stack:
            curr = stack[-1]
            if graph[curr]:
                nxt = graph[curr].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())

        path.reverse()
        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans