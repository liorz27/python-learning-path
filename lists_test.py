angry = []
reviews = ["Great cut", "Rude staff", "Bad music", "Loved it"]
for r in reviews:
    if "rude" in r.lower() or "bad" in r.lower():
        angry.append(r)
print(angry)
print(len(angry), "need a reply")
print("Loved it" in reviews)