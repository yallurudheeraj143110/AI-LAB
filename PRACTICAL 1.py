
def vacuum_agent(location, status):
    if status == "Dirty":
        return "Clean"
    elif location == "A":
        return "Move Right"
    else:
        return "Move Left"

room = {"A": "Dirty", "B": "Dirty"}
location = "A"

for i in range(5):
    print("Location:", location)
    print("Room Status:", room[location])

    action = vacuum_agent(location, room[location])
    print("Action:", action)

    if action == "Clean":
        room[location] = "Clean"
    elif action == "Move Right":
        location = "B"
    elif action == "Move Left":
        location = "A"
