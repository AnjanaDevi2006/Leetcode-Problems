class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        into = defaultdict(list)  # into[b]: the starts of the pairs that end with b
        for a, b in pairs:
            into[b].append(a)

        exits = Counter(map(itemgetter(0), pairs))
        last = next((b for b in into if len(into[b]) > exits[b]), pairs[0][1])  # more entries than exits, or anything on a cycle

        ans, stack = [], [last]
        while stack:
            if starts := into[stack[-1]]:
                stack.append(starts.pop())
            else:
                a = stack.pop()
                if stack:
                    ans.append((a, stack[-1]))

        return ans