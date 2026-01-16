import math
import random

def input():
    f1=open("G:\CSE422-Artificial Intelligence\MINIMAX\minimax2.txt", "r")
    newlines=f1.read().splitlines()
    firstmove=int(newlines[0].split(":")[1].strip())
    mindcost=float(newlines[1].split(":")[1].strip())
    lightstrength=float(newlines[2].split(":")[1].strip())
    l_strength=float(newlines[3].split(":")[1].strip())
    return firstmove, mindcost, lightstrength, l_strength

def strength(x):
    return math.log2(x+1)+(x/10)

def utility(maxv,minv,depth):
    i=random.randint(0,1)
    return strength(maxv)-strength(minv)+((-1)**i)*((random.randint(1,10))/10)-depth*0.1

def minimaxalgo(depth,maxbool,maxv,minv,alpha,beta):
    if depth==5:
        return utility(maxv,minv,depth)
    if maxbool==True:
        best=-math.inf
        for i in range(2):
            value=minimaxalgo(depth+1,False,maxv,minv,alpha,beta)
            bestone=max(best,value)
            alpha=max(alpha,bestone)
            if alpha>=beta:
                break
        return bestone
    
    elif maxbool==False:
        best=math.inf
        for i in range(2):
            value=minimaxalgo(depth+1,True,maxv,minv,alpha,beta)
            minone=min(best,value)
            beta=min(beta,minone)
            if alpha>=beta:
                break
        return minone
    
def modifiedalgominimax(depth,maxbool,maxv,minv,alpha,beta):
    if depth==5:
        return utility(maxv,minv,depth)
    if maxbool==True:
        best=-math.inf
        for i in range(2):
            value=minimaxalgo(depth+1,True,maxv,minv,alpha,beta)
            bestone=max(best,value)
            alpha=max(alpha,bestone)
            if alpha>=beta:
                break
        return bestone

def mindcontrolgame():
    firstmove,cost,lightstrength,l_strength=input()
    if firstmove==0:
        maxv,minv=lightstrength,l_strength
        chesser1="Light"
    if firstmove==1:
        maxv,minv=l_strength,lightstrength
        chesser1="L"

    util=minimaxalgo(0,True,maxv,minv,float(-math.inf),float(math.inf))
    control_utility=modifiedalgominimax(0,True,maxv,maxv,float(-math.inf),float(math.inf))
    utility_aftercost=control_utility-cost
    output(util,control_utility,utility_aftercost,chesser1)

def output(util,control_utility,utility_aftercost,chesser1):
    print(f"Minimax value without Mind Control:{round(util, 2)}")
    print(f"Minimax value with Mind Control:{round(control_utility, 2)}")
    print(f"Minimax value with Mind Control after incurring the cost:{round(utility_aftercost, 2)}")
    if util<0 and utility_aftercost>util and utility_aftercost>0:
        print(f"{chesser1} should use Mind Control.")
    
    elif util>0 and utility_aftercost>util:
        print(f"{chesser1} should not use Mind Control as the position is already winning.")

    if util<0 and utility_aftercost<0:
        print(f"{chesser1} should NOT use Mind Control as the position is losing either way.")

    if utility_aftercost<0 and util>0:
        print(f"{chesser1} should NOT use Mind Control as it backfires.")
    
mindcontrolgame()