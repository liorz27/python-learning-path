keywords = ["bad", "terrible", "rude", "late", "great"]
reviews = ["Barber was LATE", "Great fade", "Rude and bad", "Not bad at all", "Terrible wait", "Friendly staff"]
angry = []
for r in reviews :
    for k in keywords:
        if k in r.lower():
            angry.append(r)
            break
print ("Reply to these:")
for a in angry: 
    print(f'- "{a}" ')
print(f"{len(angry)} of {len(reviews)} need a reply")





        

        

    
    