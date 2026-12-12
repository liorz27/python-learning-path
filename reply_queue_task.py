reviews = [
    ("Great fade, will come back!", 5),
    ("Waited 40 minutes and nobody said sorry", 1),
    ("Love the new place", 5),
    ("Haircut was ok but the music was way too loud", 3),
    ("Rude staff at the front desk", 1),
]
queue = [] 
for text,stars in reviews:
    if stars >= 4:
     continue 
    queue.append((text,stars))
       
print("REPLY QUEUE")
for num, (r,score) in enumerate(queue, start=1):
    print(f"{num}. [{score}/5] {r[:20]}...")
print(f"{len(queue)} reviews need a reply")
    

