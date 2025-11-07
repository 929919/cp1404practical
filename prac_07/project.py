"""
Time estimate: 30 minutes
"""

import datetime


class Project:
    """Represent a project with key attributes."""

    def __init__(self, name, start_date, priority, cost_estimate, completion_percentage):
        self.name = name
        self.start_date = datetime.datetime.strptime(start_date, "%d/%m/%Y").date()
        self.priority = int(priority)
        self.cost_estimate = float(cost_estimate)
        self.completion_percentage = int(completion_percentage)

    def __str__(self):
        return (
            f"{self.name}, start: {self.start_date.strftime('%d/%m/%Y')}, "
            f"priority {self.priority}, estimate: ${self.cost_estimate:.2f}, "
            f"completion: {self.completion_percentage}%"
        )

    @classmethod
    def from_string(cls, project_str):
        """Create a Project instance from a tab-delimited string."""
        fields = project_str.strip().split("\t")
        name, start_date, priority, cost_estimate, completion_percentage = fields
        return cls(name, start_date, priority, cost_estimate, completion_percentage)

    def is_completed(self):
        """Return True if project completion is 100%."""
        return self.completion_percentage == 100

    def update(self, new_percentage="", new_priority=""):
        """
        Update the project's completion percentage and/or priority.
        Empty values keep the current data.
        """
        if new_percentage:
            self.completion_percentage = int(new_percentage)
        if new_priority:
            self.priority = int(new_priority)

    @staticmethod
    def sort_by_priority(project):
        """Return priority used for sorting Projects."""
        return project.priority
