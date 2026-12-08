import pandas as pd
from main import simulation_time
import matplotlib.pyplot as plt
import os

simulation_results = pd.read_csv("simulation_table.csv")
agents = pd.read_csv("agents.csv")

df = simulation_results.copy()
simulation_runtime = simulation_time

served = df[df["Customer Status"] == "Served"]
abandoned = df[df["Customer Status"] == "Abandoned"]
left_queue = pd.concat([served, abandoned])

wait = df["Waiting Time in Queue"]
waiters = wait[wait > 0]

wait = df["Waiting Time in Queue"]
waiters = wait[wait > 0]

agent_busy_time = agents["Total busy time"].astype(float)
total_busy = agent_busy_time.sum()


stats = {
    "Average waiting time": wait.mean(),
    "Maximum waiting time": wait.max(),
    "Average service time": served["Service Time"].mean(),
    "Average time in system": served["Time in System"].mean(),
    "Probability customer wait": (wait > 0).mean(),
    "Average time of those who wait": waiters.mean(),
    "Average time customer spends in system": df["Time in System"].mean(),
    "Server utilization": total_busy / (simulation_runtime * len(agents)),
    "Throughput": len(served) / simulation_runtime,
    "Idle time (total)": served["Idle Time of Server"].sum(),
    "Agents busy time (total)": total_busy,
}

stats_df = pd.DataFrame(
    {"Metric": list(stats.keys()), "Value": [round(v, 4) for v in stats.values()]}
)

stats_df.to_csv("results/statistics_trialB.csv", index=False)


served_with_exp = served.merge(agents[["Agent", "Experience"]], on="Agent", how="left")

plt.figure(figsize=(8, 5))
plt.hist(df["Time in System"].dropna(), bins=20, color="seagreen", edgecolor="white")
plt.title("Distribution of Time in System")
plt.xlabel("Time in system (minutes)")
plt.ylabel("Number of customers")
plt.savefig("results/plots/Trial B/time_in_system_hist.png", dpi=150, bbox_inches="tight")
plt.close()

status_counts = df["Customer Status"].value_counts()
plt.figure(figsize=(6, 5))
status_counts.plot(kind="bar", color=["steelblue", "indianred"][: len(status_counts)])
plt.title("Customer Outcomes")
plt.xlabel("Status")
plt.ylabel("Number of customers")
plt.xticks(rotation=0)
plt.savefig("results/plots/Trial B/customer_status.png", dpi=150, bbox_inches="tight")
plt.close()

order = ["Junior", "Mid", "Senior"]
data = [served_with_exp.loc[served_with_exp["Experience"] == e, "Service Time"].dropna() for e in order]
plt.figure(figsize=(8, 5))
plt.boxplot(data, labels=order)
plt.title("Service Time by Experience Level")
plt.xlabel("Experience")
plt.ylabel("Service time (minutes)")
plt.savefig("results/plots/Trial B/service_time_by_experience.png", dpi=150, bbox_inches="tight")
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(agents["Agent"], agents["Total busy time"].astype(float), color="slateblue")
plt.title("Total Busy Time per Agent")
plt.xlabel("Agent")
plt.ylabel("Busy time (minutes)")
plt.savefig("results/plots/Trial B/agent_busy_time.png", dpi=150, bbox_inches="tight")
plt.close()

avg_idle = (
    served.groupby("Agent")["Idle Time of Server"].mean()
    .reindex(agents["Agent"], fill_value=0)
)
plt.figure(figsize=(8, 5))
plt.bar(avg_idle.index, avg_idle.values, color="darkorange")
plt.title("Average Idle Time Before Service per Agent")
plt.xlabel("Agent")
plt.ylabel("Average idle time (minutes)")
plt.savefig("results/plots/Trial B/agent_idle_time.png", dpi=150, bbox_inches="tight")
plt.close()

plt.figure(figsize=(10, 5))
bins = range(0, int(simulation_time) + 31, 30)
plt.hist(df["Arrival Time"].dropna(), bins=bins, color="teal", edgecolor="white")
plt.title("Customer Arrivals Over Time")
plt.xlabel("Simulation time (minutes)")
plt.ylabel("Arrivals per 30 minutes")
plt.savefig("results/plots/Trial B/arrivals_over_time.png", dpi=150, bbox_inches="tight")
plt.close()

print("Plots saved to results/plots")