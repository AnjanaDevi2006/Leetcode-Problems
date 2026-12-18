class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        base = k * sum(cost)
        ms = [0]
        bs = [0]
        head = 0
        sn = sc = ans = 0

        for x, w in zip(nums, cost):
            sn += x
            sc += w

            val = ms[head] * sn + bs[head]
            while len(ms) - head > 1:
                nxt = ms[head + 1] * sn + bs[head + 1]
                if nxt <= val:
                    head += 1
                    val = nxt
                else:
                    break

            ans = sn * sc + base + val
            m = -sc
            b = ans - k * sc

            while len(ms) - head > 1:
                m1, b1 = ms[-1], bs[-1]
                m2, b2 = ms[-2], bs[-2]
                if (b1 - b2) * (m1 - m) >= (b - b1) * (m2 - m1):
                    ms.pop()
                    bs.pop()
                else:
                    break

            ms.append(m)
            bs.append(b)

        return ans