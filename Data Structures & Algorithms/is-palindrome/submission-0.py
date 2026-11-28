class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = s.replace(" ", "").lower()
        clean = "".join(char for char in clean if char.isalnum())
        left = 0
        right = len(clean)-1

        for i in range(len(clean)//2):
            if clean[left] != clean[right]:
                return False
            left += 1
            right -= 1
        return True
        
