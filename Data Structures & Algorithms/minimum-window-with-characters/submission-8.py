class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        shortest_sub = ""
        min_length = 99999
        required = {}
        for char in t:
            required[char] = required.get(char, 0) + 1
        left = 0
        window = {}
        formed = 0
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1
            if char in required and window[char] == required[char]:
                formed += 1
            if formed == len(required):
                while s[left] not in required or window.get(s[left], 0) > required[s[left]]:
                    window[s[left]] -= 1
                    left += 1
                if (right-left+1) < min_length:
                    shortest_sub = s[left:right+1] 
                    min_length = right - left + 1
        return shortest_sub
        