'''80. Use the .setdefault() method to initialize a missing list value inside a dictionary key.'''

data={
    "fruit":['apple']
}

#add veggies list

data.setdefault("veggies",[]).append("carrot")

# add in fruit 

data.setdefault("fruit",[]).append("banana")

#print

print(data)