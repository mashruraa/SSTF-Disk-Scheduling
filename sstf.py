requests = [176, 39, 114, 90, 26]
head = 60

print("Disk Requests:", requests)
print("Starting Head Position:", head)

total = 0
current = head

while requests:
    nearest = requests[0]
    for r in requests:
        if abs(current - r) < abs(current - nearest):
            nearest = r
    movement = abs(current - nearest)
    print(f"Head moves from {current} to {nearest} (movement = {movement})")
    total += movement
    current = nearest
    requests.remove(nearest)


print("\nTotal Head Movement:", total)
