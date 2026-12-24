class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        ALLOWED = 'abcdefghijklmnopqrstuwvxyz'
        ALLOWED += ALLOWED.upper()
        ALLOWED += '0123456789'

        while l <= r:
            lv, rv = s[l], s[r]
            while lv not in ALLOWED:
                l += 1
                if l >= len(s) - 1:
                    return True
                lv = s[l]
            while rv not in ALLOWED:
                r -= 1
                if r < 0:
                    return True
                rv = s[r]
            if lv.lower() == rv.lower():
                l += 1
                r -= 1
            else: 
                return False
        return True
            