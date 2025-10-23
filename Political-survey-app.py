import sys

# --- CONFIGURATION ---
# Define the survey questions.
# The 'weight' indicates how the 'Agree' (5) response affects the score.
# A positive weight means "Agree" leans Conservative (+), a negative weight means "Agree" leans Liberal (-).
# Scoring scale: 1 (Strongly Disagree) to 5 (Strongly Agree).
# Score Calculation: (Answer - 3) * weight
#   - If weight is +1 (Conservative): Agree (5) -> +2 points. Disagree (1) -> -2 points.
#   - If weight is -1 (Liberal): Agree (5) -> -2 points. Disagree (1) -> +2 points.

QUESTIONS = [
    {
        "id": 1,
        "text": "Taxes on corporations and the wealthy should be significantly reduced to stimulate economic growth.",
        "weight": 1  # Conservative stance
    },
    {
        "id": 2,
        "text": "The government should enact stronger regulations to combat climate change, even if it impacts industry profits.",
        "weight": -1 # Liberal stance
    },
    {
        "id": 3,
        "text": "Personal ownership of firearms is a fundamental right that should not be heavily restricted.",
        "weight": 1  # Conservative stance
    },
    {
        "id": 4,
        "text": "Healthcare and education are basic rights that should be provided and guaranteed by the state.",
        "weight": -1 # Liberal stance
    },
    {
        "id": 5,
        "text": "Immigration laws need to be significantly tightened and border security must be prioritized.",
        "weight": 1  # Conservative stance
    },
    {
        "id": 6,
        "text": "Social policies should prioritize equality and diversity over traditional cultural norms.",
        "weight": -1 # Liberal stance
    },
    {
        "id": 7,
        "text": "Government spending on social welfare programs should be substantially decreased to balance the budget.",
        "weight": 1  # Conservative stance
    },
]

# Define score ranges and their corresponding alignment labels.
MAX_POSSIBLE_SCORE = len(QUESTIONS) * 2
MIN_POSSIBLE_SCORE = len(QUESTIONS) * -2

ALIGNMENT_RANGES = [
    (MIN_POSSIBLE_SCORE, -7, "Strongly Liberal"),
    (-6, -3, "Moderately Liberal"),
    (-2, 2, "Centrist / Moderate"),
    (3, 6, "Moderately Conservative"),
    (7, MAX_POSSIBLE_SCORE, "Strongly Conservative"),
]


def display_intro():
    """Displays the welcome message and instructions."""
    print("=" * 60)
    print("        Political Stance Survey - Policy Alignment")
    print("=" * 60)
    print("Instructions:")
    print("Please respond to the following statements using a scale of 1 to 5:")
    print("  1: Strongly Disagree")
    print("  2: Disagree")
    print("  3: Neutral / Unsure")
    print("  4: Agree")
    print("  5: Strongly Agree")
    print("-" * 60)

def get_user_input(prompt):
    """Gets valid integer input from the user (1-5) or handles exit."""
    while True:
        try:
            user_input = input(f"{prompt} (1-5 or 'q' to quit): ").strip().lower()
            if user_input == 'q':
                print("\nSurvey terminated. Goodbye!")
                sys.exit(0)

            score = int(user_input)
            if 1 <= score <= 5:
                return score
            else:
                print("Invalid input. Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except EOFError:
            # Handle user pressing Ctrl+D or equivalent
            print("\nInput stream ended. Survey terminated.")
            sys.exit(0)

def take_survey():
    """Iterates through questions and calculates the total alignment score."""
    total_score = 0
    print("\nStarting Survey...\n")

    for i, q in enumerate(QUESTIONS):
        print(f"--- Question {i + 1} of {len(QUESTIONS)} ---")
        print(q['text'])

        # Get the user's answer (1-5)
        answer = get_user_input("Your Response")

        # Calculate the score contribution:
        # (Answer - 3) normalizes the scale: 1->-2, 3->0, 5->+2
        # Then multiply by weight to flip the score if the 'agree' response
        # is considered Liberal (negative weight).
        score_contribution = (answer - 3) * q['weight']

        total_score += score_contribution
        print(f"Current Total Score: {total_score}\n")

    return total_score

def analyze_score(score):
    """Determines the political alignment based on the final score."""
    print("=" * 60)
    print("        Survey Results")
    print("=" * 60)
    print(f"Total Raw Score: {score} (Range: {MIN_POSSIBLE_SCORE} to {MAX_POSSIBLE_SCORE})")

    # Find the corresponding alignment label
    alignment = "Undefined"
    for min_val, max_val, label in ALIGNMENT_RANGES:
        if min_val <= score <= max_val:
            alignment = label
            break

    print("\n--- Your Calculated Political Alignment ---")
    print(f"        {alignment}")
    print("------------------------------------------")

    # Offer some context based on the result
    if "Conservative" in alignment:
        print("\nYour responses indicate a preference for individual liberty, market solutions, and limited government intervention in economic and social spheres.")
    elif "Liberal" in alignment:
        print("\nYour responses indicate a preference for government intervention to promote social equality, environmental protection, and a robust social safety net.")
    elif "Centrist" in alignment:
        print("\nYour responses show a balanced perspective, agreeing with different policy positions across the political spectrum.")
    else:
        print("\nAnalysis complete. Thank you for participating!")

def main():
    """Main function to run the political survey application."""
    display_intro()
    final_score = take_survey()
    analyze_score(final_score)
    print("\n" * 2)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user (Ctrl+C). Exiting.")
        sys.exit(0)
