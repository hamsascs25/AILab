
# Knowledge Base using FOL statements

# Facts and rules
KB = [
    "~Human(x) | Mortal(x)",
    "Human(Socrates)"
]

# Query to prove
query = "Mortal(Socrates)"

# Resolution
def resolve(clause1, clause2):
    literals1 = clause1.split(" | ")
    literals2 = clause2.split(" | ")

    for l1 in literals1:
        for l2 in literals2:

            if l1.startswith("~") and l1[1:] == l2:
                new_clause = [
                    x for x in literals1 if x != l1
                ] + [
                    x for x in literals2 if x != l2
                ]

                return " | ".join(new_clause)

            elif l2.startswith("~") and l2[1:] == l1:
                new_clause = [
                    x for x in literals1 if x != l1
                ] + [
                    x for x in literals2 if x != l2
                ]

                return " | ".join(new_clause)

    return None


# Negate the query and add it to KB
KB.append("~" + query)

print("Knowledge Base:")
for clause in KB:
    print(clause)

print("\nApplying Resolution:")

# Resolve clauses
result = resolve(KB[0], KB[1])
print("Step 1:", result)

if result:
    final = resolve(result, KB[2])
    print("Step 2:", final)

    if final == "":
        print("\nQuery is PROVED!")
    else:
        print("\nQuery cannot be proved.")
s
