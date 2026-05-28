import numpy as np
import random
h=np.array([[random.randint(0,25),random.randint(0,25),random.randint(0,25)],[random.randint(0,25),random.randint(0,25),random.randint(0,25)],[random.randint(0,25),random.randint(0,25),random.randint(0,25)]])
acceptablewords=("axe","are","awe","bad","bag","bed","cry","cue","cup","dad","den","dim","ear","eat","end","fin","fox","fly","guy","got","gym","hot","hox","hug","ice","inn","ivy","job","jab","jug","kid","key","kin","lab","let","lit","mad","mom","mud","nap","new","nut","oak","odd","out","pad","pig","pin","qua","qis","qat","rag","rib","run","sad","she","sin","tab","tie","two","urb","ups","use","van","vet","vow","web","wag","won","xed","xis","yag","yum","yes","zap","zag","zap")
abc=("a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z")
def f(x,i):
    return x[i]
for i in range(0,3):    
    #print(f(abc,h[0][i]),end="")
start=f(abc,h[0][1])
ol=[]
for i in range(0,77):
    if start[0]==acceptablewords[i]:
      ol.append(acceptablewords[i])  
    


    
