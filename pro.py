test = {"codingal":3, "is":2, "for":2, "coding":1}
print(test)

ask = input("Which key do you want to pop: ")

if ask in test:
    test.pop(ask)
    print("Updated dictionary:", test)
else:
    print("Key not found in dictionary")