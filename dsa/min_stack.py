items = []   # each entry is [value, min_so_far]

def push(val):
    if len(items) == 0:
        items.append([val, val])
    else:
        mini = min(items[-1][1], val)
        items.append([val, mini])

def pop():
    if len(items) > 0:
        items.pop()

def top():
    if len(items) == 0:
        return 0
    return items[-1][0]

def get_min():
    if len(items) == 0:
        return 0
    return items[-1][1]


# Try it out
push(5)
push(7)
push(2)
push(10)
push(8)
push(15)

print(get_min())   # 2

push(1)
push(18)
print(top())       # 18
print(get_min())   # 1

pop()
pop()
print(get_min())   # 2