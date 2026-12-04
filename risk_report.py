from database import get_database
from difflib import SequenceMatcher

def generate_risk_report():

    voters, death = get_database()

    deceased_count = 0
    duplicate_count = 0

    for i in range(len(voters)):
        for j in range(len(death)):

            if (
                voters.iloc[i]["name"].lower()
                == death.iloc[j]["name"].lower()
                and voters.iloc[i]["date_of_birth"]
                == death.iloc[j]["date_of_birth"]
                and voters.iloc[i]["address"].lower()
                == death.iloc[j]["address"].lower()
            ):
                deceased_count += 1
                break

    for i in range(len(voters)):
        for j in range(i + 1, len(voters)):

            name = SequenceMatcher(
                None,
                str(voters.iloc[i]["name"]),
                str(voters.iloc[j]["name"])
            ).ratio()

            if name >= 0.70:
                duplicate_count += 1

    return {
        "total_voters": len(voters),
        "deceased_matches_for_review": deceased_count,
        "duplicate_candidates_for_review": duplicate_count,
        "status": "Manual verification required"
    }
