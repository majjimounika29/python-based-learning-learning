
# Case Study 10: Multi-Criteria Internship Candidate Ranking

print("===== INTERNSHIP CANDIDATE RANKING SYSTEM =====")

candidates = []
number = 5

# Evaluation weights
TECHNICAL_WEIGHT = 0.40
ACADEMIC_WEIGHT = 0.25
COMMUNICATION_WEIGHT = 0.20
PROJECT_WEIGHT = 0.15

# Collect candidate details
for i in range(number):
    print(f"\nEnter details for Candidate {i + 1}")

    name = input("Candidate name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Candidate name: ").strip()

    scores = []

    criteria = [
        "Technical Skills",
        "Academic Performance",
        "Communication Skills",
        "Project Experience"
    ]

    for criterion in criteria:
        while True:
            try:
                score = float(input(f"{criterion} score (0-100): "))

                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Store candidate details as a tuple
    candidate = (name, scores[0], scores[1],
                 scores[2], scores[3])

    candidates.append(candidate)

# Calculate weighted scores
ranked_candidates = []

for candidate in candidates:
    name, technical, academic, communication, project = candidate

    total_score = (
        technical * TECHNICAL_WEIGHT
        + academic * ACADEMIC_WEIGHT
        + communication * COMMUNICATION_WEIGHT
        + project * PROJECT_WEIGHT
    )

    ranked_candidates.append((name, total_score))

# Sort candidates by score in descending order
ranked_candidates.sort(key=lambda item: item[1], reverse=True)

# Display ranking
print("\n========== CANDIDATE RANKING ==========")

for rank, candidate in enumerate(ranked_candidates, start=1):
    name, score = candidate

    if score >= 75:
        status = "Highly Recommended"
    elif score >= 60:
        status = "Recommended"
    else:
        status = "Needs Improvement"

    print(f"\nRank       : {rank}")
    print(f"Candidate  : {name}")
    print(f"Final Score: {score:.2f}/100")
    print(f"Status     : {status}")

# Display top candidate
print("\n========== FINAL SELECTION ==========")

top_name, top_score = ranked_candidates[0]

print(f"Top Candidate : {top_name}")
print(f"Final Score   : {top_score:.2f}/100")

print("\nCandidate ranking completed successfully.")
