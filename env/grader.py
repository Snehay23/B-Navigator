def grade_easy(state):
    required = set(state["task"]["required_docs"])
    user_docs = set(state["task"]["user_docs"])

    return len(required.intersection(user_docs)) / len(required)


def grade_medium(state, correct_steps_done):
    total_steps = len(state["task"]["steps"])
    return correct_steps_done / total_steps


def grade_hard(state, success, errors):
    return (
        0.5 * success +
        0.3 * (1 - errors) +
        0.2 * (1 if len(state["task"]["user_docs"]) == len(state["task"]["required_docs"]) else 0)
    )