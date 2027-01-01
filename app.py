import os

from dotenv import load_dotenv
from flask import Flask, render_template, abort, request, flash, redirect, url_for

from db import load_projects, get_project_by_id, save_contact_message, data_source_label

load_dotenv()

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "portfolio-dev-secret-change-in-production")

# Personal info — edit these values to customize your portfolio
PERSONAL_INFO = {
    "name": "DHRU KUMAR PANDIT",
    "title": "AI Engineer | Data Scientist | Data Analyst",
    "email": "dhrupandit23@gmail.com",
    "github": "https://github.com/d-kr-p",
    "linkedin": "https://linkedin.com/in/d-kr-p05",
    "tagline": "My Projects, My Journey",
    "intro": (
        "I build practical solutions across Python, Machine Learning, "
        "Artificial Intelligence, Data Analytics, Power BI, and Web Development. "
        "This portfolio brings all of my work together in one place."
    ),
}

# Project categories used for filtering (order matters for UI)
CATEGORIES = [
    "All",
    "Python Projects",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Analytics",
    "Power BI",
    "Web Development",
    "Other Projects",
]


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/")
def home():
    """Home page — hero section + featured projects preview."""
    projects = load_projects()
    featured = projects[:3]
    return render_template(
        "index.html",
        personal=PERSONAL_INFO,
        featured_projects=featured,
        categories=CATEGORIES,
        active_page="home",
    )


@app.route("/about")
def about():
    """About Me page with skills and interests."""
    skills = [
        {"name": "Python", "level": 90},
        {"name": "Machine Learning", "level": 70},
        {"name": "Data Analytics", "level": 85},
        {"name": "Power BI", "level": 75},
        {"name": "Web Development", "level": 62},
        {"name": "SQL", "level": 78},
        {"name": "Flask / APIs", "level": 80},
        {"name": "Deep Learning", "level": 65},
    ]
    interests = [
        "Building end-to-end data products",
        "Machine learning model deployment",
        "Interactive dashboards and storytelling",
        "Clean, accessible web interfaces",
        "Automation and developer tooling",
    ]
    tools = [
        "Python", "Pandas", "NumPy", "scikit-learn", "PyTorch",
        "Flask", "React", "HTML/CSS/JS", "SQL", "Power BI",
        "Streamlit", "Git", "Jupyter", "OpenCV", "Supabase",
    ]
    return render_template(
        "about.html",
        personal=PERSONAL_INFO,
        skills=skills,
        interests=interests,
        tools=tools,
        active_page="about",
    )


@app.route("/projects")
def projects():
    """Projects listing page with search and category filter support."""
    all_projects = load_projects()
    return render_template(
        "projects.html",
        personal=PERSONAL_INFO,
        projects=all_projects,
        categories=CATEGORIES,
        active_page="projects",
    )


@app.route("/project/<project_id>")
def project_detail(project_id):
    """Individual project details page via dynamic routing."""
    project = get_project_by_id(project_id)
    if project is None:
        abort(404)
    return render_template(
        "project_detail.html",
        personal=PERSONAL_INFO,
        project=project,
        active_page="projects",
    )


@app.route("/contact", methods=["GET", "POST"])
def contact():
    """Contact page — messages are saved to Supabase when configured."""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill in all required fields.", "error")
        else:
            saved = save_contact_message(name, email, subject, message)
            if saved:
                flash("Message saved successfully!", "success")
            else:
                flash("Sorry! Failed to save your message.", "error")

            return redirect(url_for("contact"))

    return render_template(
        "contact.html",
        personal=PERSONAL_INFO,
        active_page="contact",
    )


@app.errorhandler(404)
def page_not_found(error):
    """Custom 404 page for missing routes or unknown project IDs."""
    return (
        render_template(
            "base.html",
            personal=PERSONAL_INFO,
            active_page="",
            error_404=True,
        ),
        404,
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"[portfolio] Data source: {data_source_label()}")
    app.run(debug=True, host="127.0.0.1", port=5000)
