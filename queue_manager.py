from utilities import get_random_ia, get_random_service_time, get_patience_time, get_agent
import pandas as pd
from collections import deque

def run_simulation(simulation_time, agents, current_time=0):
    table = pd.DataFrame(columns=[
        "Customer",
        "Agent",
        "Interarrival Time",
        "Arrival Time",
        "Service Time",
        "Patience Time",
        "Abandonment Time",
        "Time Service Begins",
        "Time Service Ends",
        "Waiting Time in Queue",
        "Time in System",
        "Customer Status",
        "Idle Time of Server"
    ])
    queue = deque()

    customer = 0
    next_arrival_time = 0
    next_ia = 0
    while current_time < simulation_time:
        if next_arrival_time <= current_time:
            customer += 1
            arrival_time = next_arrival_time
            ia = next_ia
            patience_time = get_patience_time()
            abandonment_time = arrival_time + patience_time

            table.loc[len(table)] = {
                "Customer": customer,
                "Agent": None,
                "Interarrival Time": ia,
                "Arrival Time": arrival_time,
                "Service Time": None,
                "Patience Time": patience_time,
                "Abandonment Time": abandonment_time,
                "Time Service Begins": None,
                "Time Service Ends": None,
                "Waiting Time in Queue": None,
                "Time in System": None,
                "Customer Status": "Waiting",
                "Idle Time of Server": None
            }

            queue.append(customer)
            next_ia = get_random_ia()
            next_arrival_time = arrival_time + next_ia


        finished_agents = agents[
            (agents["Status"] == "Busy") &
            (agents["Available At"] <= current_time)
            ]

        agents.loc[finished_agents.index, "Status"] = "Idle"

        while len(queue) > 0:
            agent = get_agent(agents)

            if agent is None:
                break

            customer_id = queue.popleft()

            customer_index = table.index[
                table["Customer"] == customer_id
                ][0]

            customer_row = table.loc[customer_index]

            if current_time > customer_row["Abandonment Time"]:
                deadline = customer_row["Abandonment Time"]
                table.loc[customer_index, "Customer Status"] = "Abandoned"
                waiting_time = deadline - customer_row["Arrival_Time"]
                table.loc[customer_index, "Waiting Time in Queue"] = waiting_time
                table.loc[customer_index, "Time in System"] = waiting_time

                continue

            service_time = get_random_service_time(agent["Experience"])
            time_service_ends = current_time + service_time

            idle_time = max(
                0, current_time - agent["Available At"]
            )

            table.loc[customer_index, "Agent"] = agent["Agent"]
            table.loc[customer_index, "Service Time"] = service_time
            table.loc[customer_index, "Time Service Begins"] = current_time
            table.loc[customer_index, "Time Service Ends"] = time_service_ends
            table.loc[customer_index, "Waiting Time in Queue"] = (
                    current_time - customer_row["Arrival Time"]
            )
            table.loc[customer_index, "Time in System"] = (
                    time_service_ends - customer_row["Arrival Time"]
            )
            table.loc[customer_index, "Customer Status"] = "Served"
            table.loc[customer_index, "Abandonment Time"] = None
            table.loc[customer_index, "Idle Time of Server"] = idle_time

            agents.loc[agent.name, "Status"] = "Busy"
            agents.loc[agent.name, "Available At"] = time_service_ends
            agents.loc[agent.name, "Total busy time"] += service_time

        busy_end_times = agents.loc[agents["Status"] == "Busy", "Available At"].astype(float)
        future_ends = busy_end_times[busy_end_times > current_time]

        candidates = [next_arrival_time] + list(future_ends)
        if not candidates:
            break

        current_time = min(candidates)

        table.to_csv("simulation_table.csv")
        agents.to_csv("agents.csv")
