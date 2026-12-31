'''127. Use yield from to delegate generator execution to a sub-generator.'''

# concept 
# for item in sub_gen():
#     yield items 

# shortcut
# yield from sub_gen()

def gen_num():
    for i in range(1,4):
     yield i


def gen_let():
   for i in range(65,69):
      yield chr(i)


def combine():
   yield from gen_num()
   yield from gen_let()

for i in combine():
   print(i)