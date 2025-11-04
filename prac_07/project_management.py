"""
Project Management Program
Estimated time: 90 minutes
"""

import os
import datetime
from operator import attrgetter
from project import Project


def main():
    """Main function with menu for project management."""
    filename = 'projects.txt'
    projects = load_projects(filename)

    running = True
    while running:
        print_menu()
        choice = input(">>> ").strip().lower()

        if choice == 'l':
            filename = input("Enter filename to load projects from: ")
            projects = load_projects(filename)

        elif choice == 's':
            filename = input("Enter filename to save projects to: ")
            save_projects(filename, projects)

        elif choice == 'd':
            display_projects(projects)

        elif choice == 'f':
            filter_date = input("Show projects that start after date (dd/mm/yyyy): ")
            filter_projects_by_date(projects, filter_date)

        elif choice == 'a':
            add_new_project(projects)

        elif choice == 'u':
            update_project(projects)

        elif choice == 'q':
            save_choice = input("Would you like to save to projects.txt? (y/n): ")
            if save_choice.lower() == 'y':
                save_projects(filename, projects)
            print("Thank you for using custom-built project management software.")
            running = False


def print_menu():
    """Display the menu options."""
    print(
        "\n- (L)oad projects\n- (S)ave projects\n- (D)isplay projects\n- (F)ilter projects by date"
        "\n- (A)dd new project\n- (U)pdate project\n- (Q)uit"
    )


def load_projects(filename):
    """Load projects from a file and return a list of Project objects."""
    projects = []
    if not os.path.exists(filename):
        print(f"Error: The file {filename} does not exist.")
        return projects

    with open(filename, 'r') as file:
        file.readline()  # skip header
        for line in file:
            project = Project.from_string(line)
            projects.append(project)
    return projects


def save_projects(filename, projects):
    """Save all projects to a file."""
    with open(filename, 'w') as file:
        file.write("Name\tStart Date\tPriority\tCost Estimate\tCompletion Percentage\n")
        for project in projects:
            file.write(
                f"{project.name}\t{project.start_date.strftime('%d/%m/%Y')}\t"
                f"{project.priority}\t{project.cost_estimate}\t{project.completion_percentage}\n"
            )


def display_projects(projects):
    """Display incomplete and completed projects sorted by priority."""
    incomplete = [p for p in projects if not p.is_completed()]
    completed = [p for p in projects if p.is_completed()]

    print("Incomplete projects:")
    incomplete.sort(key=Project.sort_by_priority)
    for project in incomplete:
        print(f"  {project}")

    print("Completed projects:")
    completed.sort(key=Project.sort_by_priority)
    for project in completed:
        print(f"  {project}")


def filter_projects_by_date(projects, filter_date):
    """Display projects starting after the given date, sorted by start date."""
    date_obj = datetime.datetime.strptime(filter_date, "%d/%m/%Y").date()
    filtered_projects = [p for p in projects if p.start_date > date_obj]
    filtered_projects.sort(key=attrgetter('start_date'))

    for project in filtered_projects:
        print(f"{project}")


def add_new_project(projects):
    """Prompt user to add a new project."""
    print("Let's add a new project")

    name = input("Name: ")
    start_date_str = input("Start date (dd/mm/yyyy): ")
    start_date = datetime.datetime.strptime(start_date_str, "%d/%m/%Y").date()
    priority = int(input("Priority: "))
    cost_estimate = float(input("Cost estimate: $"))
    completion_percentage = int(input("Percent complete: "))

    new_project = Project(name, start_date, priority, cost_estimate, completion_percentage)
    projects.append(new_project)


def update_project(projects):
    """Update completion percentage and priority for a selected project."""
    for index, project in enumerate(projects):
        print(f"{index} {project}")

    project_choice = int(input("Project choice: "))
    project = projects[project_choice]

    new_percentage = input(f"New Percentage (current: {project.completion_percentage}): ")
    project.completion_percentage = int(new_percentage) if new_percentage else project.completion_percentage

    new_priority = input(f"New Priority (current: {project.priority}): ")
    project.priority = int(new_priority) if new_priority else project.priority


if __name__ == "__main__":
    main()
