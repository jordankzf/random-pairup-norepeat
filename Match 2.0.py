import random
with open("members.txt") as f:
    textFile = f.readlines()
dataMaster = [line.strip() for line in textFile if line.strip()]
if len(set(dataMaster)) != len(dataMaster):
    raise SystemExit("Please use a unique name for each member in members.txt.")
latecomers = []
data1 = dataMaster.copy()
data2 = dataMaster.copy()

def makePairs(dataSet, previousOdd=None):
    random.shuffle(dataSet)
    if len(dataSet) > 1 and len(dataSet) % 2 and dataSet[0] == previousOdd:
        index = random.randrange(1, len(dataSet))
        dataSet[0], dataSet[index] = dataSet[index], dataSet[0]
    return [[dataSet.pop(), dataSet.pop()] for _ in range(len(dataSet) // 2)]

def getOddMember(dataSet):
    if len(dataSet) == 0:
        print("\nThere are an even number of members :)")
    else:
        print("\nUh oh! " + dataSet.pop(0) + " is all alone :(")

session1 = makePairs(data1)
previousOdd = data1[0] if data1 else None

print("Session 1:")
count = 0
for line in session1:
    count += 1
    print(str(count) + ". ", end='')
    print(line[0] + " and " + line[1])
getOddMember(data1)

print("\nAdd latecomers, separated by line. Enter 0 once finished.")

while True:
    entry = input(" > ").strip()
    if entry == "0":
        break
    if entry in dataMaster or entry in latecomers:
        print("That name is already in the list.")
    elif entry:
        latecomers.append(entry)

data2 += latecomers
session2 = makePairs(data2, previousOdd)
previousPairs = {frozenset(pair) for pair in session1}

# Both members of a repeated pair can safely swap with anyone outside it.
for index, pair in enumerate(session2):
    if frozenset(pair) not in previousPairs:
        continue
    if len(session2) > 1:
        other = session2[index - 1]
        pair[1], other[1] = other[1], pair[1]
    elif data2:
        pair[1], data2[0] = data2[0], pair[1]
    else:
        print("\nSession 2:")
        print("No new pair is possible with just these two members.")
        raise SystemExit

print("\nSession 2:")
count = 0
for line in session2:
    count += 1
    print(str(count) + ". ", end='')
    print(line[0] + " and " + line[1])
getOddMember(data2)
