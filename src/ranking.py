import pandas as pd

def rank_results(names, scores):
    df = pd.DataFrame({
        "Resume": names,
        "Final Score": scores
    })
    return df.sort_values(by="Final Score", ascending=False)