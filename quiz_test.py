pair = ("Dana", 90)
name = "dana"
name.upper()
print(pair)
print(name)


scores = [5, 2, 4, 1]
for s in scores:
    if s >= 4:
        continue
    print(s)
print(len(scores))
print("Part 1 END")

scores = [5, 2, 4, 1]
for s in scores:
    if s >= 4:
        pass
    print(s)
print(len(scores))

leads = [("Dana", 90), ("Yossi", 40), ("Rami", 75)]
print(leads[1:])
for i, (name, score) in enumerate(leads[:2], start=1):
    print(f"{i}. {name[:3]} {score}")