items= ["apples", "banana", "apples","grapes", "grapes", "pineapple", "orange", "mango"]

duplicateItem= set()
for i in items:
    if i in duplicateItem:
        print(" First duplicate item is: ", i)
        break
    else:
        duplicateItem.add(i)







