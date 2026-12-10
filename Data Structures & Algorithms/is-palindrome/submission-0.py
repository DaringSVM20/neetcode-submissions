class Solution:
    def isPalindrome(self, s: str) -> bool:
        # We have to clean the string first
        clean = ""

        for ch in s:
            if ch.isalnum():
                clean += ch.lower()
        return clean == clean[::-1]