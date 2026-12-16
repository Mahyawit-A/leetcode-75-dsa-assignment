class Solution:
    def decodeString(self, s: str) -> str:
        count_s = []
        string_s = []
        current_n = 0
        current_s = ""
        for i in s:
            if i.isdigit():
                current_n = current_n * 10 + int(i)
            elif i == "[":
                count_s.append(current_n)
                string_s.append(current_s)
                current_n = 0
                current_s = ""
            elif i == "]":
                prev_s = string_s.pop()
                repeat_c = count_s.pop()
                current_s = prev_s + current_s * repeat_c
            else:
                current_s+=i
        return current_s
