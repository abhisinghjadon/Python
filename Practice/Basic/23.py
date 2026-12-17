'''23. Use the identity operator is to compare two identical integer literals, and then
compare two identical list objects. Explain the difference.'''

# ==  check karta hai ki kya dono ki value same hai.

# is  check karta hai ki kya dono variable memory mein ek hi
#       object ko point kar rahe hain (matlab unka memory address / id() same hai ya nahi).

a=10
b=10
print("Number compare ")
print(a==b)

l1=[1,2,3]
l2=[1,2,3]
print("List compare ")
print("List is : ",l1 is l2)
print("List == : ",l1 == l2)