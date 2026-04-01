import random
from env.tasks import get_task
from env.grader import grade_easy, grade_medium, grade_hard

class BureaucracyEnv:
    def __init__(self):
        self.state_data = None
        self.done = False
        self.correct_steps = 0
        self.total_steps = 0

    def reset(self):
        task_level = random.choice(["easy", "medium", "hard"])
        task = get_task(task_level)

        self.state_data = {
            "task_level": task_level,
            "task": task
        }

        self.done = False
        self.correct_steps = 0
        self.total_steps = 0

        return self.state_data

    def step(self, action):
        reward = 0
        info = {}

        task = self.state_data["task"]
        level = self.state_data["task_level"]

        self.total_steps += 1

        # 🟢 EASY TASK
        if level == "easy":
            if action["action_type"] == "submit_document":
                doc = action.get("document")

                if doc in task["required_docs"] and doc not in task["user_docs"]:
                    task["user_docs"].append(doc)
                    reward += 0.3
                    self.correct_steps += 1
                else:
                    reward -= 0.2

            if set(task["required_docs"]).issubset(set(task["user_docs"])):
                self.done = True
                reward += 0.7

            score = grade_easy(self.state_data)

        # 🟡 MEDIUM TASK
        elif level == "medium":
            if action["action_type"] == "next_step":
                current_index = task["steps"].index(task["current_step"])

                if current_index + 1 < len(task["steps"]):
                    task["current_step"] = task["steps"][current_index + 1]
                    reward += 0.3
                    self.correct_steps += 1
                else:
                    self.done = True
                    reward += 0.7
            else:
                reward -= 0.2

            score = grade_medium(self.state_data, self.correct_steps)

        # 🔴 HARD TASK
        elif level == "hard":
            if action["action_type"] == "submit_document":
                doc = action.get("document")

                if doc in task["required_docs"] and doc not in task["user_docs"]:
                    task["user_docs"].append(doc)
                    reward += 0.3
                    self.correct_steps += 1
                else:
                    reward -= 0.3
                    task["rejections"] += 1

            if set(task["required_docs"]).issubset(set(task["user_docs"])):
                self.done = True
                reward += 1.0

            errors = task["rejections"]
            success = 1 if self.done else 0

            score = grade_hard(self.state_data, success, errors)

        # ✅ FINAL SCORE (0–1)
        info["score"] = round(score, 2)

        # 🔥 NEW: EXPLAINABILITY (JUDGE WINNER FEATURE)
        info["explanation"] = {
            "task_level": level,
            "correct_steps": self.correct_steps,
            "total_steps": self.total_steps
        }

        return self.state_data, reward, self.done, info

    def state(self):
        return self.state_data