class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        max_score = values[0]
        left = values[0]

        for i in range(1, len(values)):
            score = left + values[i] - i

            max_score = max(max_score, score)

            left = max(values[i] + i, left)

        return max_score
