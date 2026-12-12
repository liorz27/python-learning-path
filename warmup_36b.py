def tag(style):
    print("Styling...")
    return "#" + style

def label(name):
    print(f"Hi {name}")

slots = [("Dana", 10), ("Avi", 14)]

a = tag("fade")
b = label("Dana")
print(a)
print(b)
print(slots[1][1])