import random 
first_child=""
second_child="" 
parent1="000111000"
parent2="111000111"

splitpoint1= random.randint(1,len(parent1)-2)
splitpoint2= random.randint(splitpoint1+1,len(parent1)-1)

first_child=parent1[:splitpoint1]+parent2[splitpoint1:splitpoint2]+parent1[splitpoint2:]
second_child=parent2[:splitpoint1]+parent1[splitpoint1:splitpoint2]+parent2[splitpoint2:]

print("splitpoint1:",splitpoint1)   
print("splitpoint2:",splitpoint2)
print("first_child:",first_child)   
print("second_child:",second_child) 