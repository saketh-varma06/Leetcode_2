class Solution:
    def strongPasswordCheckerII(self, s: str) -> bool:
        if len(s)<8:
            return False
        is_lower=False
        is_upper=False
        is_digit=False
        is_special=False
        is_samechar=False
        for i in range(len(s)):
            if s[i].isupper():
                is_upper = True
            if s[i].islower():
                is_lower= True
            if s[i].isdigit():
                is_digit=True
            if s[i] in "!@#$%^&*()-+":
                is_special=True
        for i in range(1,len(s)):
            if(s[i]==s[i-1]):
                is_samechar=True
        return is_lower and is_upper and is_digit and is_special and not is_samechar