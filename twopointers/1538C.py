# Codeforces 1538C - Number of Pairs
# Topic: Sorting + Two Pointers
# Difficulty: 1200
import sys
data=sys.stdin.read().split()
t=int(data[0])
idx=1
out=[]
def count_pairs(b,limit):
    ans=0
    left=0
    right=len(b)-1
    while left < right:
        if b[left] + b[right] <=limit:
            ans+=right-left
            left+=1
        else:
            right-=1
    return ans
for i in range(t):
    n=int(data[idx])
    l=int(data[idx+1])
    r=int(data[idx+2])
    a=sorted(map(int,data[idx+3:idx+3+n]))
    idx+=3+n
    out.append(str(count_pairs(a,r) - count_pairs(a,l-1)))
print("\n".join(out))
        

