def find_project(project_id):
    return {
        "id": project_id,
        "name": "Education Platform"
    }


def create_project(project_id, name):
    return {
        "id": project_id,
        "name": name
    }


def assign_employee(project_id, employee_id):
    project = find_project(project_id)

    if project and employee_id > 0:
        return {
            "project_id": project_id,
            "employee_id": employee_id,
            "status": "assigned"
        }

    return None


def get_project(project_id):
    return find_project(project_id)


def archive_project(project_id):
    project = find_project(project_id)

    if project:
        return "Project archived"

    return "Project not found"
