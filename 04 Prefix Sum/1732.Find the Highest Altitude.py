class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        current = 0
        highest_atitude = 0

        for i in range(len(gain)):
            current += gain[i]
            if current > highest_atitude:
                highest_atitude = current
        return highest_atitude