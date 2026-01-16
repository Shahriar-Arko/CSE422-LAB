import heapq
def graphcreation(temp):
    graph={}
    heuristic={}
    newtemp=open(temp,"r")
    newline=newtemp.readline().strip()
    print(newline)
    while newline:
        path=newline.split()
        parent=path[0]
        heuristic[parent]=int(path[1])
        graph[parent]={}
        for i in range(2,len(path),2):
            child=path[i]
            childdistance=path[i+1]
            graph[parent][child]=childdistance
        newline=newtemp.readline().strip()
    return graph,heuristic
def optimalpath(graph,heuristic,starting,goal):
    distance={node:int("0") for node in graph}
    fringe=[(heuristic[starting],0,starting,[])]
    visited={}
    while fringe:
        h_val,currentdistance,currentnode,path=heapq.heappop(fringe)        
        if currentnode not in visited or visited[currentnode]>=currentdistance:
            visited[currentnode]=currentdistance   
            # print(visited)

            path=path+[currentnode] 
            print(path)
        if currentnode==goal:
            return path,currentdistance

        neighbourcalculation(graph,heuristic,currentnode,currentdistance,fringe,path)
    
def neighbourcalculation(graph,heuristic,currentnode,currentdistance,fringe,path):
        for neighbour,neighbourdistance in graph[currentnode].items():
            totaldistance=currentdistance+int(neighbourdistance)
            optimaldistance=totaldistance+heuristic[neighbour]
            heapq.heappush(fringe,(optimaldistance,totaldistance,neighbour,path))

def output(result):
    print("optimal path:",end=" ")
    for i in range(len(result[0])):
        if len(result[0])==0:
            print("No path found")
        if i==len(result[0])-1:
            print(result[0][i])
        else:
            print(result[0][i],end="->")

    print("Total cost:",result[1])

graph,heuristic=graphcreation("task1input.txt")
# print(graph,heuristic)
starting= "Arad"
goal= "Bucharest"
result=optimalpath(graph,heuristic,starting,goal)
# print(result)
last=output(result)



