def freq(n):
    count={}
    for x in n:
        count[x]=count.get(x,0)+1
    return count

class Solution:

    def isAnagram(self, s: str, t: str) ->bool:
        f1 = freq(s)
        f2 = freq(t)

        if(f1==f2):
            return True
        else:
            return False

        