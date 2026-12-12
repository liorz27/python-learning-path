reviews = ["Great haircuts", "BAD service","Nice Job","It was OK", "Terrible Haircuts","Not bad at all, great barber!", "Amazing Work", "bad experience", "Awesome barbershop"]
count_total = 0
count_angry = 0 
for review in reviews:
    count_total+=1
    if "bad" in review.lower() or "terrible" in review.lower():
        count_angry+=1
        print("ANGRY:", review)
        

print("Scan done")
print(f"{count_angry} of {count_total} need a reply")