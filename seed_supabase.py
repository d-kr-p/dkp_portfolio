"""
Seed Supabase with projects from projects.json.

Usage:
  1. Create a Supabase project and run supabase_schema.sql in the SQL Editor.
  2. Copy .env.example → .env and set SUPABASE_URL + SUPABASE_KEY.
  3. Run:  python seed_supabase.py
"""

import json
import os
import sys

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECTS_FILE = os.path.join(BASE_DIR, "projects.json")


def main():
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_KEY", "").strip()

    if not url or not key or "YOUR_PROJECT" in url:
        print("Missing SUPABASE_URL or SUPABASE_KEY in .env")
        print("Copy .env.example to .env and add your Supabase credentials.")
        sys.exit(1)

    from supabase import create_client

    client = create_client(url, key)

    with open(PROJECTS_FILE, "r", encoding="utf-8") as file:
        projects = json.load(file)

    rows = []
    for index, project in enumerate(projects):
        rows.append(
            {
                "id": project["id"],
                "name": project["name"],
                "short_description": project.get("short_description", ""),
                "category": project.get("category", "Other Projects"),
                "technologies": project.get("technologies", []),
                "thumbnail": project.get("thumbnail", ""),
                "github": project.get("github", ""),
                "live_demo": project.get("live_demo", ""),
                "overview": project.get("overview", ""),
                "problem_statement": project.get("problem_statement", ""),
                "objectives": project.get("objectives", []),
                "features": project.get("features", []),
                "screenshots": project.get("screenshots", []),
                "workflow": project.get("workflow", []),
                "sort_order": index,
                "is_featured": index < 3,
            }
        )

    print(f"Upserting {len(rows)} projects into Supabase...")
    response = client.table("projects").upsert(rows, on_conflict="id").execute()
    print(f"Done. Rows returned: {len(response.data or [])}")
    print("Open your Flask app — it will load projects from Supabase.")


if __name__ == "__main__":
    main()
