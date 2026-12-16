class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        for char in range(len(cleaned)//2):
            if cleaned[char] != cleaned[~char]:
                return False
        return True
            