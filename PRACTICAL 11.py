
facts = {"Rain", "Cloudy"}

rules = [
    ({"Rain"}, "WetRoad"),
    ({"WetRoad"}, "DriveCarefully"),
    ({"Cloudy", "Rain"}, "CarryUmbrella"),
    ({"CarryUmbrella"}, "StayDry")
]

def forward_chaining(facts, rules):
    while True:
        new_fact = False

        for conditions, conclusion in rules:
            if conditions.issubset(facts):
                if conclusion not in facts:
                    facts.add(conclusion)
                    print("Derived:", conclusion)
                    new_fact = True

        if not new_fact:
            break

    return facts

result = forward_chaining(facts, rules)

print("Final Facts:")
for fact in sorted(result):
    print(fact)
