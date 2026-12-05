
import re

print("=" * 40)
print("     PASSWORD SECURITY CHECKER")
print("=" * 40)

password = input("Enter your password: ")

score = 0
suggestions = []

if len(password) >= 12:
    score += 1
else:
    suggestions.append("Use at least 12 characters.")

if re.search(r"[A-Z]", password):
    score += 1
else:
    suggestions.append("Add uppercase letters.")

if re.search(r"[a-z]", password):
    score += 1
else:
    suggestions.append("Add lowercase letters.")

if re.search(r"[0-9]", password):
    score += 1
else:
    suggestions.append("Add numbers.")

if re.search(r"[^A-Za-z0-9]", password):
    score += 1
else:
    suggestions.append("Add special characters.")

print("\nPASSWORD ANALYSIS")
print("-" * 40)

if score <= 2:
    print("Strength: WEAK")
elif score <= 4:
    print("Strength: MEDIUM")
else:
    print("Strength: STRONG")

print("Security Score:", score, "/ 5")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nAll basic checks passed!")

print("\nAnalysis completed!")
