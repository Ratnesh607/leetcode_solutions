class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for i in range(n)]
        group_graph = [[] for i in range(m)]
        item_indegree = [0] * n
        group_indegree = [0] * m
        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def Topo(graph, indegree, nodes):
            q = deque()
            for i in nodes:
                if indegree[i] == 0:
                    q.append(i)

            ans = []
            while q:
                curr = q.popleft()
                ans.append(curr)
                for i in graph[curr]:
                    indegree[i] -= 1
                    if indegree[i] == 0:
                        q.append(i)

            if len(ans) == len(nodes):
                return ans

            return []

        group_items = [[] for i in range(m)]
        for i in range(n):
            group_items[group[i]].append(i)

        group_order = Topo(group_graph, group_indegree, range(m))
        if not group_order:
            return []

        ans = []
        for g in group_order:
            items = Topo(item_graph, item_indegree, group_items[g])
            if len(items) != len(group_items[g]):
                return []

            ans.extend(items)

        return ans
        