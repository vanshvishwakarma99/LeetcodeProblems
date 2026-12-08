class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        word_len = len(words[0])
        total_len = word_len * len(words)
        target = Counter(words)
        ans = []

        for i in range(len(s) - total_len + 1):
            sub = s[i : i + total_len]
            chunks = [sub[j : j + word_len] for j in range(0, total_len, word_len)]
            if Counter(chunks) == target:
                ans.append(i)

        return ans