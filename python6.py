age = int(input("Enter your age: "))
can_swim = input("Can you swim? (yes/no): ").lower()
has_lifeguard = input("Is a lifeguard present? (yes/no): ").lower()


if age < 5:
    print("Age Group: Toddler")
elif age <= 12:
    print("Age Group: Child")
elif age <= 17:
    print("Age Group: Teenager")
else:
    print("Age Group: Adult")


if age >= 13 and can_swim == "yes" and has_lifeguard == "yes":
    print("Deep Pool: Allowed")
else:
    print("Deep Pool: Not Allowed")


if age < 13 or can_swim == "no":
    print("Shallow End: Recommended")
else:
    print("Shallow End: Optional")

if not has_lifeguard == "yes":
    print("Reminder: A lifeguard must be present!")
else:
    print("Reminder: Follow all pool safety rules.")