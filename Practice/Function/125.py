'''125. Read a large text file line-by-line using a generator to minimize memory
consumption.'''

def reader(path):
    with open(path,"r") as file:
        for line in file:
            yield line.strip("\n")

for line in reader('Practice\Function\demo.txt'):
    print(line)