'''. Use the .pop() method to implement a basic stack (LIFO) structure with list operations.'''

stack=list()

count=0
while True:

    x= input(f"Enter Value in Stack for {count} index or type 'exit' for complete stack input :")

    if x.lower()=='exit':
        break
    else:
        stack.append(x)
        count+=1


print("="*30)
print(f"{'Stack Print':^30}")
print("="*30)

while len(stack)!=0:
    print(f"Element at index {len(stack)-1} : {stack.pop()}")