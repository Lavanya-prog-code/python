

#mising numbers
num1=34571
list1=[1,7,5,4,3]
list1_min=min(list1)
list1_max=max(list1)
for i in range(list1_min,list1_max):
    if i not in list1:
        print(i)


#cumulative sum of list
list1=[[1,2,5][-3,4,5,6],[42,33]]
sum=0
for i in list1:
    for j in i:
        sum +=j
    print(sum)

#method1
list1=[]
import copy
list2=copy.deepcopy(list1)

#method2
list2=[]
for i in list1:
    list2.append(i)


rank_list=[]
for i in list1:
    for j in range(len(list2)):
        if i ==list1[j]:
            rank_list.append(j+1)
            break
print(rank_list)

