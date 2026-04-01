import random
from env.environment import BureaucracyEnv

def simple_agent(obs):
    task = obs["task"]
    level = obs["task_level"]

    if level == "medium":
        return {"action_type": "next_step"}
    else:
        required = task.get("required_docs", [])
        user_docs = task.get("user_docs", [])

        missing_docs = [doc for doc in required if doc not in user_docs]

        if missing_docs:
            return {"action_type": "submit_document", "document": missing_docs[0]}
        else:
            return {"action_type": "submit_document", "document": "aadhaar"}


def run_episode(seed=42):
    random.seed(seed)   # 🔥 KEY ADDITION

    env = BureaucracyEnv()
    obs = env.reset()

    total_reward = 0

    while True:
        action = simple_agent(obs)
        obs, reward, done, info = env.step(action)

        total_reward += reward

        if done:
            final_score = info.get("score", 0)
            break

    return total_reward, final_score


if __name__ == "__main__":
    rewards = []
    scores = []

    for i in range(5):
        r, s = run_episode(seed=i)  # 🔥 controlled variation
        rewards.append(r)
        scores.append(s)

    print("\n=== RESULTS ===")
    print("Average Reward:", sum(rewards)/len(rewards))
    print("Average Score:", sum(scores)/len(scores))