import pandas as pd

agents = pd.DataFrame({
    "Agent": ["A1", "A2", "A3", "A4", "A5", "A6"],
    "Experience": ["Junior", "Junior", "Mid", "Mid", "Senior", "Senior"],
    "Status": ["Idle", "Idle", "Idle", "Idle", "Idle", "Idle"],
    "Total busy time": [0, 0, 0, 0, 0, 0],
    "Available At": [0, 0, 0, 0, 0, 0],
})

ia_distribution = pd.DataFrame({
    "interarrival Time": [1, 2, 3],
    "probability": [0.75, 0.20, 0.05],
})

ia_distribution["cumulative_sum"] = ia_distribution["probability"].cumsum()
ia_distribution["segments"] = ia_distribution["cumulative_sum"]*1000


service_time_distributions = {
    "Junior": pd.DataFrame({
        "service time": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        "probability": [0.02, 0.05, 0.10, 0.15, 0.18, 0.18, 0.14, 0.10, 0.05, 0.03]
    }),

    "Mid": pd.DataFrame({
        "service time": [3, 4, 5, 6, 7, 8, 9, 10, 11],
        "probability": [0.05, 0.10, 0.15, 0.20, 0.20, 0.14, 0.08, 0.05, 0.03],
    }),

    "Senior": pd.DataFrame({
        "service time": [3, 4, 5, 6, 7, 8, 9, 10],
        "probability": [0.10, 0.20, 0.25, 0.20, 0.12, 0.08, 0.03, 0.02]
    })
}

for experience, distribution in service_time_distributions.items():
    distribution["segments"] = (
        distribution["probability"].cumsum() * 1000
    ).round().astype(int)

