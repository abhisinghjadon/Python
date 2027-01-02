'''146. Override __len__, __getitem__, and __setitem__ to support indexing on
custom collection classes'''

class Mylist:
    def __init__(self,items):
        self.items=items

    def __len__(self):
        return len(self.items)

    def __getitem__(self,index):
        return self.items[index]

    def __setitem__(self,index,value):
        self.items[index]=value

c=Mylist([10,20,30,40,50])

print(len(c))
print(f"Value at index 3 : {c[3]}")
c[3]=100
print(f"Update index 3 Now value : {c[3]}")