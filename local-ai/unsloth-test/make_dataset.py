import json
from collections import Counter

# One line of the file is one conversation: a list of role/content messages.
EXAMPLES = [
    ("I was charged twice for the same order.", "billing"),
    ("My invoice shows the wrong amount.", "billing"),
    ("I need a copy of last month's receipt.", "billing"),
    ("Why did my card get charged again?", "billing"),
    ("The refund never arrived in my account.", "billing"),
    ("My parcel hasn't arrived yet.", "shipping"),
    ("Can I change the delivery address?", "shipping"),
    ("The tracking page shows no updates.", "shipping"),
    ("My package arrived damaged.", "shipping"),
    ("When will my order be delivered?", "shipping"),
    ("I can't log in to my account.", "account"),
    ("How do I reset my password?", "account"),
    ("I want to close my account.", "account"),
    ("Please update the email on my profile.", "account"),
    ("My account is locked after failed logins.", "account"),
    ("The app crashes when I upload a file.", "technical"),
    ("I keep getting a 500 error at checkout.", "technical"),
    ("The export button does nothing.", "technical"),
    ("Why is the site so slow today?", "technical"),
    ("I found a bug in the mobile app.", "technical"),
]


def to_row(question, label):
    # Labels must be spelled identically in every row, or the model learns
    # several different answers for the same kind of ticket.
    return {
        "messages": [
            {"role": "user", "content": f"Classify this support ticket: {question}"},
            {"role": "assistant", "content": label},
        ]
    }


rows = [to_row(question, label) for question, label in EXAMPLES]

# JSONL: one complete JSON object per line, so the trainer can stream rows.
with open("train.jsonl", "w", encoding="utf-8") as f:
    for row in rows:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print(f"Wrote {len(rows)} rows to train.jsonl")
print("Label counts:", dict(Counter(label for _, label in EXAMPLES)))
print("First row:", json.dumps(rows[0]))

