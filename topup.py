def t(a,b,c):
 x=a*b
 x=x+c
 if x>50000:
  x=50000
 y=x*0.1
 print("total:",x)
 print("fee:",y)
 return x,y