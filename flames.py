str1=str(input('enter the girlname'))
str2=str(input('enter the boyname'))
list1=list(str1)
list2=list(str2)
for ch in str1:
    if ch in list2:
        list1.remove(ch)
        list2.remove(ch)
result=''.join(list1+list2)
x=len(result)


def solving_to(es): 
    str3="FLAMES"
    list3=list(str3)
    index=0
    while len(list3)>1:
        ei=(index+es-1)%len(list3)
        list3.pop(ei)
        index=ei%len(list3)
    return list3[0]

y=solving_to(x)
if y=='F':
    print('Friends')
elif y=='L':
    print('Lovers')
elif y=='A':
    print('Affectionate')
elif y=='M':
    print('Marriage')
elif y=='E':
    print('Enemies')
elif y=='S':
    print('Siblings')























              
