class Project:

    def __init__(self, project_id, name):
        self.project_id = project_id
        self.name = name

    def get_details(self):
        return {
            "id": self.project_id,
            "name": self.name
        }

    def is_active(self):
        return True

    def close_project(self):
        return "Project closed"
