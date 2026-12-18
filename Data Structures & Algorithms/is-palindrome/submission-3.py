class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = ""
        for char in s:
            if char.isalnum():
                char = char.lower()
                newstr += char

        return newstr == newstr[::-1]
