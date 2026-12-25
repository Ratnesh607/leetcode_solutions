class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        freq = [0]*26
        for i in word:
            freq[ord(i) - ord("a")] += 1

        score = 0
        for i in range(len(chars)):
            score += min(limits[i], freq[ord(chars[i]) - ord("a")])

        return score