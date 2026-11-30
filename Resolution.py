
# STEP 1. Input FOL Statements

FOL_statements = {
    'a': "∀x: food(x) → likes(John, x)",
    'b': "food(Apple) ∧ food(Vegetables)",
    'c': "∀x∀y: eats(x, y) ∧ ¬killed(x) → food(y)",
    'd': "eats(Anil, Peanuts) ∧ alive(Anil)",
    'e': "∀x: eats(Anil, x) → eats(Harry, x)",
    'f': "∀x: alive(x) → ¬killed(x)",
    'g': "∀x: ¬killed(x) → alive(x)",
    'h': "likes(John, Peanuts)"
}

print("=== STEP 1: Given FOL Statements ===")
for key, val in FOL_statements.items():
    print(f"{key}. {val}")


# STEP 2. Eliminate Implications

print("\n=== STEP 2: After Removing Implications ===")

CNF_imp_removed = {
    'a': "¬food(x) ∨ likes(John, x)",
    'b1': "food(Apple)",
    'b2': "food(Vegetables)",
    'c': "¬eats(x, y) ∨ killed(x) ∨ food(y)",
    'd1': "eats(Anil, Peanuts)",
    'd2': "alive(Anil)",
    'e': "¬eats(Anil, x) ∨ eats(Harry, x)",
    'f': "¬alive(x) ∨ ¬killed(x)",
    'g': "killed(x) ∨ alive(x)"
}

for key, val in CNF_imp_removed.items():
    print(f"{key}. {val}")


# STEP 3. Standardize Variables and Drop Quantifiers

print("\n=== STEP 3: Standardized Variables ===")

for key, val in CNF_imp_removed.items():
    print(f"{key}. {val}")

print("All variables are universally quantified.")


# STEP 4. Final CNF Knowledge Base

print("\n=== STEP 4: Final CNF Clauses ===")

KB = [
    ["~food(x)", "likes(John,x)"],
    ["food(Apple)"],
    ["food(Vegetables)"],
    ["~eats(x,y)", "killed(x)", "food(y)"],
    ["eats(Anil,Peanuts)"],
    ["alive(Anil)"],
    ["~eats(Anil,x)", "eats(Harry,x)"],
    ["~alive(x)", "~killed(x)"],
    ["killed(x)", "alive(x)"]
]

for clause in KB:
    print(" OR ".join(clause))


# STEP 5. Negate the Goal

print("\n=== STEP 5: Negation of Goal ===")

goal = "likes(John,Peanuts)"
negated_goal = "~likes(John,Peanuts)"

print("Original Goal:", goal)
print("Negated Goal:", negated_goal)

KB.append([negated_goal])


# STEP 6. Resolution

print("\n=== STEP 6: Resolution Proof ===")

# Resolve alive(Anil) and
# ~alive(x) OR ~killed(x)

print("\nResolution 1:")
print("alive(Anil)")
print("~alive(x) OR ~killed(x)")
print("Resolvent: ~killed(Anil)")

# Resolve eats(Anil,Peanuts) and
# ~eats(x,y) OR killed(x) OR food(y)

print("\nResolution 2:")
print("eats(Anil,Peanuts)")
print("~eats(x,y) OR killed(x) OR food(y)")
print("Resolvent: killed(Anil) OR food(Peanuts)")

# Resolve ~killed(Anil) with previous result

print("\nResolution 3:")
print("~killed(Anil)")
print("killed(Anil) OR food(Peanuts)")
print("Resolvent: food(Peanuts)")

# Resolve food(Peanuts) and
# ~food(x) OR likes(John,x)

print("\nResolution 4:")
print("food(Peanuts)")
print("~food(x) OR likes(John,x)")
print("Resolvent: likes(John,Peanuts)")

# Resolve with negated goal

print("\nResolution 5:")
print("likes(John,Peanuts)")
print("~likes(John,Peanuts)")
print("Resolvent: Empty Clause (□)")


# STEP 7. Final Result

print("\n=== STEP 7: Final Result ===")

print("Empty Clause Generated (□)")
print("Contradiction Found!")
print("Therefore, the negated goal is false.")
print("\nCONCLUSION: John likes Peanuts.")
print("GOAL PROVED SUCCESSFULLY!")
