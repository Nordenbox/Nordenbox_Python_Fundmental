import random

unsortedList = random.sample(range(0, 2000), 2000)
sortedList = []
print("Unsorted List: ", unsortedList)

for k in range(0, len(unsortedList)):
    minimumElement = min(unsortedList)
    sortedList.append(minimumElement)
    unsortedList.remove(minimumElement)
    
print("Sorted List: ", sortedList)
 