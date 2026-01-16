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
    return math.log2(x + 1)+(x / 10)

def utility(maxv, minv):
    i=random.randint(0,1)
    return strength(maxv)-strength(minv) + ((-1)**i)*((random.randint(1,10))/10)

def mindcontrolgame():
    firstmove,cost,lightstrength,l_strength=input()
    
    if firstmove==0:
        maxv,minv=lightstrength,l_strength
    else:
        maxv,minv=l_strength,lightstrength
    
    util=utility(maxv, minv)
    control_utility=utility(maxv, maxv)
    utility_aftercost=control_utility-cost
    
    output(util,control_utility,utility_aftercost)

def output(util,control_utility,utility_aftercost):
    print(f"Minimax value without Mind Control:{round(util,2)}")
    print(f"Minimax value with Mind Control:{round(control_utility,2)}")
    print(f"Minimax value with Mind Control after incurring the cost:{round(utility_aftercost,2)}")
    
    if utility_aftercost>util:
        print("Light should use Mind Control.")

    elif util<0 and utility_aftercost<0:
        print("Light should NOT use Mind Control as the position is losing either way.")

    elif utility_aftercost<0:
        print("Light should NOT use Mind Control as it backfires.")
    
    else:
        print("Light should NOT use Mind Control as the position is already winning.")




mindcontrolgame()