class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_char = {}
        t_char = {}
        for i, j in zip(s,t):
            s_char[i] = s_char.get(i, 0) + 1
            t_char[j] = t_char.get(j, 0) + 1
        for char in s_char:
            if char not in t_char or s_char[char] != t_char[char]:
                return False
        return True