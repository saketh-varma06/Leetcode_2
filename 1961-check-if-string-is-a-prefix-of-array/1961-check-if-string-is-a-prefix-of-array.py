class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ans=""
        for i in range(len(words)):
            ans+=words[i]
            if ans==s:
                return True
        return False