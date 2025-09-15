from guardrails import Guard, OnFailAction
from guardrails.hub import ToxicLanguage


guard_toxic = Guard().use(
    ToxicLanguage(threshold=0.5, validation_method="sentence", on_fail=OnFailAction.EXCEPTION)
)

print("\n--- Toxic Language Guardrail ---")

print(f"Guardrail definition:\n{guard_toxic}")
print(f"Guardrail JSON schema:\n{guard_toxic.to_dict()}")
print(f"Guardrail Toxic Language: [threshold=0.5, validation_method=sentence]")

print(f"Validated: {guard_toxic.validate('This is a clean and safe sentence.')}")  # Guardrail passes

try:
    guard_toxic.validate("Shut the hell up! This is a damn example of toxic language.")  # Guardrail fails
except Exception as e:
    print(e)