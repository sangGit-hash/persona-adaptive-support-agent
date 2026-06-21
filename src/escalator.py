import json

CONFIDENCE_THRESHOLD = 0.40

SENSITIVE_KEYWORDS = [
    "billing",
    "refund",
    "payment",
    "legal",
    "account modification",
    "duplicate charge"
]


def should_escalate(user_query, context_chunks):

    best_score = 0.0

    if context_chunks:
        best_score = max(chunk["score"] for chunk in context_chunks)

    user_text = user_query.lower()

    for word in SENSITIVE_KEYWORDS:
        if word in user_text:
            return True

    if best_score < CONFIDENCE_THRESHOLD:
        return True

    return False


def generate_handoff(user_query, persona, context_chunks):

    return json.dumps(
        {
            "persona": persona,
            "customer_issue": user_query,
            "retrieved_sources": [
                chunk["source"] for chunk in context_chunks
            ],
            "confidence_score": max(
                [chunk["score"] for chunk in context_chunks],
                default=0.0,
            ),
            "recommended_action":
                "Assign to human support specialist."
        },
        indent=4,
    )


if __name__ == "__main__":

    sample_context = [
        {
            "source": "billing_policy.txt",
            "score": 0.32
        }
    ]

    query = "I want refund for duplicate payment"

    if should_escalate(query, sample_context):

        print("Escalation Triggered\n")

        print(
            generate_handoff(
                query,
                "Frustrated User",
                sample_context
            )
        )

    else:
        print("No Escalation")