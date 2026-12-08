from agent import ia_distribution, service_time_distributions
import random


def get_random_ia():
    digit = random.randint(0, 999)
    if digit == 0:
        digit = 1000

    for i in range(ia_distribution.size):
        previous = 0 if i == 0 else ia_distribution.iloc[i-1]["segments"]
        current = ia_distribution.iloc[i]["segments"]
        if previous < digit <= current:
            return ia_distribution.iloc[i]["interarrival Time"]
    return None



def get_random_service_time(experience):
    distribution = service_time_distributions[experience]

    digit = random.randint(1, 1000)

    for i in range(distribution.size):
        previous = 0 if i == 0 else distribution.iloc[i-1]["segments"]
        current = distribution.iloc[i]["segments"]

        if previous < digit <= current:
            return distribution.iloc[i]["service time"]

    return None

def get_patience_time():
    patience_time = random.randint(5, 15)
    return patience_time

def get_agent(agents):
    idle_agents = agents[agents["Status"] == "Idle"]
    senior_agents = idle_agents[idle_agents["Experience"] == "Senior"]
    mid_agents = idle_agents[idle_agents["Experience"] == "Mid"]
    junior_agents = idle_agents[idle_agents["Experience"] == "Junior"]

    if len(senior_agents) >= 1:
        return senior_agents.loc[
            senior_agents["Total busy time"].idxmin()
        ]

    elif len(mid_agents) >= 1:
        return mid_agents.loc[
            mid_agents["Total busy time"].idxmin()
        ]

    elif len(junior_agents) >= 1:
        return junior_agents.loc[
            junior_agents["Total busy time"].idxmin()
        ]

    else:
        return None
