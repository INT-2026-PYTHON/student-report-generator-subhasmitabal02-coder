"""gradebook.reports — build a printable report from grade records."""

# TODO: use a RELATIVE import to pull from the sibling stats module.
# from .stats import average_per_student, subjects_offered, top_scorer, passing_students

from .stats import average_per_student, subjects_offered, top_scorer, passing_students
def format_report(records: list[dict]) -> str:
    total_records = len(records)
    subjects = sorted(subjects_offered(records))
    averages = average_per_student(records)
    top_student, top_average = top_scorer(records)
    passed = passing_students(records)
    report_lines = [
        f"Total Records: {total_records}",
        f"Subjects Offered: {', '.join(subjects)}",
        "Average Scores per Student:"
    ] + [f"  {name}: {avg}" for name, avg in sorted(averages.items())] + [
        f"Top Scorer: {top_student} ({top_average})",
        f"Passing Students: {', '.join(passed)}"
    ]
    return "\n".join(report_lines)
    """
    Build a human-readable, multi-line report.

    The report MUST include:
      - Total number of records
      - Sorted list of subjects offered
      - Average score for each student (alphabetical order)
      - The top scorer (name + average)
      - The list of passing students (threshold 60.0)
    """
    # TODO: implement
    
