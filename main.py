term=1
n=1
s=0
while  term>=0.000001:
    term=1/n**2
    s+=term
    n+=1
print(s)
