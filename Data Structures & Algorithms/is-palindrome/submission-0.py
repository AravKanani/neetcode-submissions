class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c for c in s.lower() if c.isalnum())

        for i in range(len(s) // 2):
            if s[i] == s[-1-i]:
                continue
            else: 
                return False
        return True