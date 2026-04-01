def get_task(task_level="easy"):
    
    if task_level == "easy":
        return {
            "task_name": "document_completion",
            "required_docs": ["aadhaar", "address_proof"],
            "user_docs": ["aadhaar"]
        }

    elif task_level == "medium":
        return {
            "task_name": "process_navigation",
            "steps": ["upload_docs", "verify", "submit"],
            "current_step": "upload_docs"
        }

    elif task_level == "hard":
        return {
            "task_name": "rejection_recovery",
            "required_docs": ["aadhaar", "address_proof", "income_proof"],
            "user_docs": ["aadhaar"],
            "rejections": 1,
            "issue": "missing_income_proof"
        }

    else:
        raise ValueError("Invalid task level")