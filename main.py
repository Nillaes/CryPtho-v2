###----------FUNCTIONS----------###
import random
def fileReader(filePath):
    with open(filePath, "r") as File:
        return File.read()

def databaseLoader(List):
    DBS = {}
    index = 0
    for i in List:
        DBS[i] = index
        index += 1
    return DBS

def databaseInverter(DBS):
    RDBS = {}
    val = 0
    for i in DBS:
        RDBS[val] = i
        val += 1
    return RDBS

def crypt(text, seed, DBS, RDBS):
    random.seed(seed)
    return "".join([RDBS[(DBS[x] + random.randint(0,10000))% len(DBS)] for x in list(text)])

def deCrypt(text, seed, DBS, RDBS):
    random.seed(seed)
    return "".join([RDBS[(DBS[x] - random.randint(0,10000))% len(DBS)] for x in list(text)])

###------------MAIN-------------###
List = fileReader("list.txt")
DBS = databaseLoader(List)
RDBS = databaseInverter(List)
print(DBS)
text = input("Insert text here:")
seed = input("Key:")
cmd = input("What do you want me to do? [C/D]\n--> ").lower()

while not cmd in ["c", "encrypt", "crypt", "d", "decrypt"]:
    cmd = input("What do you want me to do? [C/D]\n-->").lower()

if cmd in ["c", "encrypt", "crypt"]:
    print(crypt(text, seed, DBS, RDBS))
if cmd in ["d", "decrypt"]:
    print(deCrypt(text, seed, DBS, RDBS))

input("Copyright 2018©")
