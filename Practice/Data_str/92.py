'''92. Create a double-ended queue using collections.deque and demonstrate left-side insertions and pops'''
from collections import deque
queue = deque()


while True:
    var = input("Enter a value in Queue (or type 'exit' to stop): ")
    if var.lower() == 'exit':
        print("*" * 10, "Insertion Complete", "*" * 10)
        break
    else:
        queue.appendleft(var)
        print("Current Queue:", queue)

print("\nFinal Queue after insertions:", queue)


if queue:
    removed = queue.popleft()
    print("Popped from left:", removed)
    print("Queue after popleft():", queue)
else:
    print("Queue is empty, nothing to pop.")