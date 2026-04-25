def linear_Search(A,x):
    for i in range(0,len(A)):
        if A[i]==x:
            print("search is succes at position") 
            return i
        return -1
        print("search is not succes")

import time
import matplotlib.pyplot as plt
element=[i*1000 for i in range(1,4)]
plt.xlabel("list length")
plt.ylabel("time complexity")
t=[]
for i in range(1,40):
    start=time.time()
    linear_Search(A,1)
    end=time.time()
    t.append(end-start)
    print("time taken for linear Search", n, i*1000,"element" is end.start,"seconds")
plt.plot(element,time,label="linear_Search")
plt.grid()
plt.legend()
plt.show()
