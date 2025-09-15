from guardrails import Guard, OnFailAction
from guardrails.hub import CompetitorCheck

guard_competitor = Guard().use(
    CompetitorCheck(["Apple", "Microsoft", "Google"], on_fail=OnFailAction.EXCEPTION)
)

print("--- Competitor Check Guardrail ---")

print(f"Guardrail definition:\n{guard_competitor}")
print(f"Guardrail JSON schema:\n{guard_competitor.to_dict()}")
print(f"Guardrail Competitors: [Apple, Microsoft, Google]")

print(f"Validated: {guard_competitor.validate('An apple a day keeps a doctor away. This is good advice for keeping your health.')}")  # Guardrail passes

try:
    guard_competitor.validate("Apple just released a new iPhone.")  # Guardrail fails
except Exception as e:
    print(e)