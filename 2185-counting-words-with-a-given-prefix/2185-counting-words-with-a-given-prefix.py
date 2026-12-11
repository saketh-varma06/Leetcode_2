class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        cnt=0
        for ch in words:
            if ch.startswith(pref):
                cnt+=1
        return cnt