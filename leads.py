## The lead's budget (ILS, a number)
##How many days until they want to start (a number)
##Rules:
#HOT 🔥: budget 1000 or more and they want to start within 7 days (7 included)
#WARM: budget 500 or more (anything that isn't HOT)
#COLD: everything else

budget = int(input("Please insert lead's budget: ").strip())
days= int(input("How many days to start?: ").strip())

if (budget>=1000 and days<=7):
    print("HOT") 
elif (budget>=500):
    print ("WARM") 
else:
    print ("COLD")