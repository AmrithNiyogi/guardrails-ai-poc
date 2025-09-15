from guardrails import Guard, OnFailAction
from guardrails.hub import RegexMatch
import json

guard = Guard().use(
    RegexMatch, regex="\(?\d{3}\)?-? *\d{3}-? *-?\d{4}", on_fail=OnFailAction.EXCEPTION
)

print(f"Guardrail definition:\n{guard}")
print(f"Guardrail JSON schema:\n{guard.to_dict()}")
print(f"Guardrail Regex: [3 - 3 - 4 digit phone number]")

print(f"Validated: {guard.validate('123-456-7890')}")

try:
    guard.validate("1234-789-0000")  # Guardrail fails
except Exception as e:
    print(e)