"""gradebook.stats — aggregate statistics over grade records."""


def average_per_student(records: list[dict]) -> dict[str, float]:
    """Map each student name to their average score, rounded to 2 decimals."""
    # TODO: implement
    student_scores={}
    for record in records:
        name=record["name"]
        score=record["score"]
        student_scores.setdefault(name,[]).append(score)
    averages={}
    for name, score in student_scores.items():    
        averages[name]=round(sum(score)/len(score),2)

    return averages


def subjects_offered(records: list[dict]) -> set[str]:
    """Return the set of unique subjects across all records."""
    # TODO: implement
    return set(record["subject"] for record in records)


def top_scorer(records: list[dict]) -> tuple[str, float]:
    """Return (name, average) for the student with the highest average."""
    # TODO: implement
    averages = average_per_student(records)
    top_student = max(averages, key=averages.get)
    return (top_student, averages[top_student])


def passing_students(records: list[dict], threshold: float = 60.0) -> list[str]:
    """Return names whose average >= threshold, sorted alphabetically."""
    # TODO: implement
    averages = average_per_student(records)
    return sorted([name for name, avg in averages.items() if avg >= threshold])
