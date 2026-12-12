reviews = ["Great fade", "Rude staff", "Love it", "Cold coffee", "STOP", "Bad music"]
for r in reviews:
    if r == "STOP":
        break
    if r.startswith("Great") or r.startswith("Love"):
        pass
    print(f"Reply needed: {r}")
print("Done")