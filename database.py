import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATASET = os.path.join(BASE_DIR, "dataset")

def load_voters():
    return pd.read_csv(
        os.path.join(DATASET, "cleaned_voters.csv")
    )

def load_death_registry():
    return pd.read_csv(
        os.path.join(DATASET, "death_registry.csv")
    )

def get_database():
    voters = load_voters()
    death = load_death_registry()
    return voters, death
