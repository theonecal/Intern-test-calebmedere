"""Deterministic learner progress summaries."""


def certificate_status(passed_quizzes, project_passed=False):
    if not isinstance(passed_quizzes, int):
        raise TypeError("passed_quizzes must be a whole number")
    if passed_quizzes < 0 or passed_quizzes > 6:
        raise ValueError("passed_quizzes must be between 0 and 6")

    quizzes_remaining = 6 - passed_quizzes
    project_remaining = 0 if project_passed else 1

    if quizzes_remaining == 0 and project_remaining == 0:
        level = "eligible"
        message = (
            "All six quizzes and the final project are passed. "
            "A digital certificate should arrive by email within 5 working days (§4). "
            "Certificates do not expire (§4)."
        )
    else:
        level = "in_progress"
        actions = []
        if quizzes_remaining:
            actions.append(
                "pass 1 more quiz"
                if quizzes_remaining == 1
                else f"pass {quizzes_remaining} more quizzes"
            )
        if project_remaining:
            actions.append("pass the final project")
        message = (
            "To become eligible for a certificate, "
            + " and ".join(actions)
            + ". The certificate is issued only after all six quizzes and the final project are passed (§4)."
        )

    return {
        "level": level,
        "passed_quizzes": passed_quizzes,
        "quizzes_remaining": quizzes_remaining,
        "project_passed": project_passed,
        "message": message,
    }
