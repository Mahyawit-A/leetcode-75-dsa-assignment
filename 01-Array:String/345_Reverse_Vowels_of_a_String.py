class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"
        letter = list(s)
        left = 0
        right = len(letter) - 1

        while left < right:
            if letter[left] not in vowels:
                left += 1
            elif letter[right] not in vowels:
                right -= 1
            else:
                letter[left], letter[right] = letter[right], letter[left]
                left += 1
                right -= 1
        return "".join(letter)
