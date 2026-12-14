class Solution:
    def compress(self, chars: list[str]) -> int:
        cnt=1
        i=1
        while i<len(chars):
            if chars[i]==chars[i-1]:
                cnt+=1
                chars.pop(i)
            else:
                if cnt>1:
                    for j in str(cnt):
                        chars.insert(i,j)
                        i+=1
                cnt=1
                i+=1
        if cnt>1:
            for j in str(cnt):
                chars.append(j)      
        return len(chars)