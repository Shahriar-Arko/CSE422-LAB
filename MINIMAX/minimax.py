import random
import math

def strength(x):
    return math.log2(x+1) + (x/10)

def utility(maxv,minv,i):
    i=random.randint(0,1)
    # print(i)
    return strength(maxv)-strength(minv)+((-1)**i)*((random.randint(1,10))/10)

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
    
def maingames():
    f1=open("G:\CSE422-Artificial Intelligence\MINIMAX\minimaxinput.txt","r")
    newline=f1.read().splitlines() 
    # print(newline)
    starting=int(newline[0].split(":")[1].strip())
    # print(starting)
    magnusstrength=int(newline[1].split(":")[1].strip())
    Caruanastrength=int(newline[2].split(":")[1].strip())
    magnus=0
    Caruana=0
    draw=0
    maxplayer=""
    minplayer=""
    gamecount=0
    winner=""
    allcount={}
    for i in range(4):
        if  (i%2==0 and starting==0) or (i%2!=0 and starting==1):
            maxv=magnusstrength
            minv=Caruanastrength
            maxplayer="Magnus"
            minplayer="Caruana"
        else:
            maxv=Caruanastrength
            minv=magnusstrength 
            maxplayer="Caruana"
            minplayer="Magnus"
        utility=minimaxalgo(0,True,maxv,minv,-math.inf,math.inf)   
    
        if utility>0:
            if maxplayer=="Magnus":
                magnus+=1
                gamecount+=1
            else:
                
                Caruana+=1
                gamecount+=1
            winner=maxplayer       
        elif utility<0:
            
            if minplayer=="Caruana":
                
                Caruana+=1
                gamecount+=1
            else:
           
                magnus+=1
                gamecount+=1
            winner=minplayer
        else:
            draw+=1
        
        # allcount.append((i,winner,utility))
        allcount[i]={"winner":winner,"utility":utility}

    output(allcount,magnus,Caruana,draw,winner)
    # print(allcount)

def output(allcount,magnus,Caruana,draw,winner):
    for gamecount,data in allcount.items():
        winner=data["winner"]
        utility=data["utility"]
        if winner!="Draw":
            print(f"Game {gamecount+1} Winner : {winner} (utility Value: {round(utility,2)})")
        else:
            print(f"Game {gamecount+1} Draw (utility Value: {round(utility,2)})")   

    print(f"Magnus Carlsen wins:{magnus}")
    print(f"Fabiano Caruana wins:{Caruana}")
    print(f"Draw:{draw}")
    if magnus>Caruana:
        print(f"Overall Winner : Magnus Carlsen")
    elif Caruana>magnus:
        print(f"Overall Winner : Fabiano Caruana")
    else:
        print("Final Result","Draw")

maingames()