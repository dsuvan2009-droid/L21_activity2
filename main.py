dictionary = {"codingal": 2, "is": 2, "best": 2, "for": 1, "coding": 2}

print("The original dictionary is : " + str(dictionary))

k = 2
result = 0

for key in dictionary:
    if dictionary[key] == k:
        result += 1

print("The frequency of k is: " +str(result))