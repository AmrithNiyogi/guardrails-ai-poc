# config.py
from guardrails import Guard
from guardrails.hub import RegexMatch, LLMCritic, ToxicLanguage, CompetitorCheck, ValidJson, BanList

name_case = Guard(
    # This line is important since the Guard's name property will act as the primary key for lookup.
    name="name-case",
    description="Checks that a string is in Title Case format."
).use(
    RegexMatch(regex="^(?:[A-Z][^\\s]*\\s?)+$")
)

llm_critic = Guard(
    name="llm-critic",
    description="Checks that the text is factually accurate."
    ).use(
        LLMCritic(
            metrics={
                "informative": {"description": "Captures main points", "threshold": 75},
                "coherent": {"description": "Organized & easy to follow", "threshold": 50},
                "concise": {"description": "Free of repetition", "threshold": 50},
                "engaging": {"description": "Interesting & holds attention", "threshold": 50},
            },
            max_score=100,
            llm_callable="gpt-3.5-turbo",
            on_fail="exception",
    )
)

phone_number = Guard(
    name="phone-number",
    description="Checks that a string is a valid phone number in the format XXX-XXX-XXXX."
).use(
    RegexMatch(regex="\(?\d{3}\)?-? *\d{3}-? *-?\d{4}")
)


toxic_language = Guard(
    name="toxic-language",
    description="Checks that the text does not contain toxic language."
).use(
    ToxicLanguage(threshold=0.5, validation_method="sentence", on_fail="exception")
)

competitor_check = Guard(
    name="competitor-check",
    description="Checks that the text does not mention competitors."
).use(
    CompetitorCheck(["Apple", "Microsoft", "Google"], on_fail="exception")
)

guard_json = Guard(
    name="valid-json",
    description="Checks that the output is valid JSON."
    ).use(
        ValidJson, 
        on_fail="exception"
    )

guard_ban = Guard(
    name="ban-list",
    description="Checks that the text does not contain banned words."
).use(
    BanList(banned_words=["codename", "athena"])
)
