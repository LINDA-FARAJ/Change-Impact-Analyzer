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

    if project:
        return {
            "project_id": project_id,
            "employee_id": employee_id
        }

    return None


def get_project(project_id):
    return find_project(project_id)
