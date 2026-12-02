import sys
data=sys.stdin.read().split()
t=int(data[0])
idx=1
out=[]
for i in range(t):
    n=int(data[idx])
    a=sorted(map(int,data[idx+1:idx+1+n]))
    idx+=1+n
    best=0
    for s in range(2,2*n+1):
        count=0
        left=0
        right=n-1
        while left < right:
            total=a[left] + a[right]
            if total ==s:
                count+=1
                left+=1
                right-=1
            elif total <s:
                left+=1
            else:
                right-=1
        best=max(best,count)
    out.append(str(best))
print("\n".join(out))