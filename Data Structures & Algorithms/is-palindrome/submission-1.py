class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        for char in range(len(cleaned)//2):
            complement = char * (-1) 
            complement -= 1
            if cleaned[char] != cleaned[complement]:
                return False
        return True
            