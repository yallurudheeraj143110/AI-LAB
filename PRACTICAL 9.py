
state = {
    ("On", "A", "B"),
    ("OnTable", "B"),
    ("OnTable", "C"),
    ("Clear", "A"),
    ("Clear", "C")
}

def move_to_table(state, x, y):
    if ("On", x, y) in state and ("Clear", x) in state:
        state.remove(("On", x, y))
        state.add(("OnTable", x))
        state.add(("Clear", y))
        return True
    return False

def move_onto(state, x, z):
    if ("OnTable", x) in state and ("Clear", x) in state and ("Clear", z) in state:
        state.remove(("OnTable", x))
        state.remove(("Clear", z))
        state.add(("On", x, z))
        state.add(("Clear", x))
        return True
    return False

plan = []

if move_to_table(state, "A", "B"):
    plan.append("Move A to Table")

if move_onto(state, "B", "C"):
    plan.append("Move B onto C")

print("Planning Steps:")
for step in plan:
    print(step)

goal = {
    ("OnTable", "A"),
    ("On", "B", "C")
}

print("Goal Achieved:", goal.issubset(state))
