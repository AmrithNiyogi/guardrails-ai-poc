from guardrails import Guard, settings

settings.use_server = True

name_guard = Guard(name="name-case")

validation_outcome = name_guard.validate("John Doe")

print(f"Validation outcome: {validation_outcome}")


phone_guard = Guard(name="phone-number")

validation_outcome = phone_guard.validate("(1234-456-7890")
print(f"Validation outcome: {validation_outcome}")