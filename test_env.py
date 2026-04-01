from env.environment import BureaucracyEnv

env = BureaucracyEnv()

obs = env.reset()
print("Initial State:", obs)

task = obs["task"]

for _ in range(10):

    if obs["task_level"] == "medium":
        action = {"action_type": "next_step"}
    else:
        required = task.get("required_docs", [])
        user_docs = task.get("user_docs", [])

        missing_docs = [doc for doc in required if doc not in user_docs]

        if missing_docs:
            action = {"action_type": "submit_document", "document": missing_docs[0]}
        else:
            action = {"action_type": "submit_document", "document": "aadhaar"}

    obs, reward, done, info = env.step(action)

    print("\nStep Result:")
    print(obs)
    print("Reward:", reward)
    print("Score:", info["score"])   # 🔥 IMPORTANT

    if done:
        print("✅ Task Completed!")
        break

print("Explanation:", info["explanation"])    