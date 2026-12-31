
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECTS_FILE = os.path.join(BASE_DIR, "projects.json")


def _normalize_project(row):
    """Normalize project data into the shape templates expect."""
    if not row:
        return None

    def as_list(value):
        if value is None:
            return []

        if isinstance(value, list):
            return value

        if isinstance(value, str):
            try:
                parsed = json.loads(value)
                return parsed if isinstance(parsed, list) else []
            except json.JSONDecodeError:
                return []

        return list(value)

    return {
        "id": row.get("id"),
        "name": row.get("name", ""),
        "short_description": row.get("short_description", ""),
        "category": row.get("category", "Other Projects"),
        "technologies": as_list(row.get("technologies")),
        "thumbnail": row.get("thumbnail") or "",
        "github": row.get("github") or "",
        "live_demo": row.get("live_demo") or "",
        "overview": row.get("overview") or "",
        "problem_statement": row.get("problem_statement") or "",
        "objectives": as_list(row.get("objectives")),
        "features": as_list(row.get("features")),
        "screenshots": as_list(row.get("screenshots")),
        "workflow": as_list(row.get("workflow")),
    }


def _load_projects_from_json():
    """Read projects from the local JSON file."""
    try:
        with open(PROJECTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            if not isinstance(data, list):
                print("[db] projects.json must contain a list.")
                return []

            return [
                _normalize_project(item)
                for item in data
                if isinstance(item, dict)
            ]

    except FileNotFoundError:
        print(f"[db] File not found: {PROJECTS_FILE}")
        return []

    except json.JSONDecodeError as error:
        print(f"[db] Invalid JSON: {error}")
        return []

    except OSError as error:
        print(f"[db] Error reading projects.json: {error}")
        return []



def save_contact_message(name, email, subject, message):
    """
    Save contact form submissions to local contact_messages.json.
    Returns True on success, False on failure.
    """

    CONTACT_FILE = os.path.join(BASE_DIR, "contact_messages.json")

    contact = {
        "name": name,
        "email": email,
        "subject": subject or "",
        "message": message
    }

    try:
        if os.path.exists(CONTACT_FILE):
            with open(CONTACT_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                data = []
        else:
            data = []

        data.append(contact)

        with open(CONTACT_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        return True

    except (OSError, json.JSONDecodeError) as error:
        print(f"[db] Failed to save contact message: {error}")
        return False


def load_projects():
    """Load all projects from projects.json."""
    return _load_projects_from_json()


def get_project_by_id(project_id):
    """Return one project by its ID, or None."""
    for project in load_projects():
        if project and project.get("id") == project_id:
            return project

    return None


def data_source_label():
    """Return the active data source."""
    return "json"
