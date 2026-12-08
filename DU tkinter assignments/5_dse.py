l=[1,2,3,2,4,3,2,6,4,6,6,6]
d={}
for i in l:
    if i not in d:
        c=0
        for j in l:
            if(i==j):
                c=c+1
        d[i]=c
print(d)