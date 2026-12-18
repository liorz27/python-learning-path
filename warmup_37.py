def is_open(hour:int) -> bool:
    """Return True if the shop is open (9 to 20)."""
    return 9 <= hour <=20

print(is_open(8), is_open(9), is_open(20), is_open(21))

items = ["a", "b", "c", "d", "e"]
print(items[2:4], items[:2])

print(10 / 2)


#output1 :False True True False 
# output2 : ['c', 'd'] ['a', 'b']
# output3: 5.0  
