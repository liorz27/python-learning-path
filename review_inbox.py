count_total =0 
count_angry= 0
while True:
    review=input("Insert review: ") 
    review_low = review.lower()
    if "bad" in review_low or "terrible" in review_low:
        print("ANGRY:", review) 
        count_angry+=1
    if  review!= "": 
        count_total+=1
    if review == "": 
        break 
        
print("Scan done")
print(f"{count_angry} of {count_total} need a reply") 