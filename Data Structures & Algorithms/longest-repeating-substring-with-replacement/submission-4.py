class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count, l, res = {}, 0, 0
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1   # 右邊字元進 window
            while (r - l + 1) - max(count.values()) > k:  # 要改的字元超過 k
                count[s[l]] -= 1                   # 左邊字元移出
                l += 1
            res = max(res, r - l + 1)
        return res