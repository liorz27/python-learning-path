review = "  Cold coffee, rude staff  "
clean = review.strip()
print(clean.upper())
clean=clean.replace("rude", "slow")
print(clean)
print(clean.startswith("Cold"))
print(clean.split(", "))