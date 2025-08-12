N=int(input("No of elements in array:"))
a=list(map(int,input("Elements:").split()))
s=sum(a)
if s%3!=0:
    print("False")
else:
    current_sum=0
    count=0
    for i in range(N):
      current_sum += a[i]
      if current_sum == s // 3:
        count += 1
        current_sum = 0
      if count == 2 and i!=N-1:
        print("True")
        break
    else:
      print("False")
