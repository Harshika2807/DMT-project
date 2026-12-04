import pandas as pd
from difflib import SequenceMatcher

voters = pd.read_csv("dataset/cleaned_voters.csv")

def similarity(a, b):
    return SequenceMatcher(None, str(a), str(b)).ratio()

print("===== DUPLICATE DETECTION =====")

found = False

for i in range(len(voters)):
    for j in range(i + 1, len(voters)):

        name_score = similarity(
            voters.iloc[i]["name"],
            voters.iloc[j]["name"]
        )

        address_score = similarity(
            voters.iloc[i]["address"],
            voters.iloc[j]["address"]
        )

        phone_match = (
            voters.iloc[i]["phone"] == voters.iloc[j]["phone"]
        )

        dob_match = (
            voters.iloc[i]["date_of_birth"]
            == voters.iloc[j]["date_of_birth"]
        )

        if name_score >= 0.70 and (
            phone_match or
            (dob_match and address_score >= 0.70)
        ):
            found = True

            print("\nPossible Duplicate Found")
            print("Voter ID 1:", voters.iloc[i]["voter_id"])
            print("Voter ID 2:", voters.iloc[j]["voter_id"])
            print("Name Similarity:", round(name_score, 2))
            print("Address Similarity:", round(address_score, 2))

if not found:
    print("No duplicate candidates found.")
