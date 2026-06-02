def mergesort(l,r,q):
    #分治，赋值指针、pivot，递归，循环比较，较小的进去tmp,没有遍历完的一队补入tmp，装回q
    if l>=r:
        return
    mid = (l+r)//2
    mergesort(l,mid,q)
    mergesort(mid+1,r,q)
    i = l
    j = mid+1
    tmp = []
    while i<=mid and j<=r:
        if q[i]<=q[j]:
            tmp.append(q[i])
            i+=1
        else:
            tmp.append(q[j])
            j += 1
    while i<=mid:
        tmp.append(q[i]);i+=1
    while j<=r:
        tmp.append(q[j]);j+=1
    q[l:r+1] = tmp
def main():
    import sys
    data_input = sys.stdin.read().split()
    n = int(data_input[0])
    q = [int(_) for _ in data_input[1::]]
    mergesort(0,n-1,q)
    print(*q)
if __name__ == "__main__":
    main()