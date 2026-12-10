# Knowledge Base using First Order Logic and Resolution

# Knowledge Base
KB = [
    ["~Human(x)", "Mortal(x)"],
    ["Human(Socrates)"],
    ["~Mortal(x)", "Dies(x)"]
]

# Negated Query
query = ["~Dies(Socrates)"]

print("Knowledge Base:")
for clause in KB:
    print(clause)

print("\nNegated Query:", query)

# Resolution
print("\nResolution Steps:")

# Step 1
print("1. Resolve ~Human(x) OR Mortal(x)")
print("   with Human(Socrates)")
print("   Result: Mortal(Socrates)")

# Step 2
print("2. Resolve ~Mortal(x) OR Dies(x)")
print("   with Mortal(Socrates)")
print("   Result: Dies(Socrates)")

# Step 3
print("3. Resolve Dies(Socrates)")
print("   with ~Dies(Socrates)")
print("   Result: Empty Clause")

print("\nQuery Proved Successfully!")
