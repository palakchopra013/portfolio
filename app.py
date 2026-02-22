from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Vanisha Chopra",
    "title": "AI Engineer & Automation Specialist",
    "tagline": "Building AI-powered systems, industrial automation pipelines, and semiconductor design workflow tools to improve real-world engineering productivity.",
    "github": "https://github.com/palakchopra013",
    "linkedin": "https://www.linkedin.com/in/vanisha-chopra-a11487270",
    "leetcode": "https://leetcode.com/u/vanishachopra/"
}

KPIS = {
    "efficiency": "97%+",
    "internships": 4,
    "ai_projects": 3,
    "domains": ["AI/ML", "Automation", "Semiconductor", "Industrial Systems"]
}

SKILLS = {
    "AI & ML": ["NLP", "RAG", "Embeddings", "Vector DBs", "Neo4j Knowledge Graphs", "LLMs (Ollama)"],
    "Backend & APIs": ["Python", "Flask", "FastAPI", "REST APIs"],
    "Automation": ["Python Scripting", "Unix/Linux", "Cadence Virtuoso Automation", "PDK Workflows"],
    "Data & Storage": ["SQLite", "PostgreSQL", "MySQL", "CSV Pipelines"],
    "Frontend": ["HTML", "CSS", "JavaScript", "React"],
    "Core ECE": ["VLSI", "Semiconductor Devices", "EDA Tools", "Digital Electronics"]
}

EXPERIENCES = [
    {
        "company": "STMicroelectronics",
        "role": "Software Automation Intern",
        "duration": "Aug 2025 – Present",
        "summary": "Designed automation and AI systems for semiconductor PDK validation and internal engineering knowledge workflows.",
        "details": [
            "Automated PDK callback comparison in Cadence Virtuoso, reducing validation cycles from ~3 days to a few hours.",
            "Built a Python automation engine to extract, compare, and classify callback mismatches across Top and Bottom PDKs.",
            "Designed CSV-based reporting with XML + HTML frontend visualization, including color-coded and clickable debugging views.",
            "Deployed solution internally over ARTE, becoming the first implementation of such automation at ST Noida.",
            "Built an internal AI chatbot using local LLMs (Ollama), RAG, and Neo4j knowledge graphs to improve knowledge access for P-cell engineers."
        ],
        "tech": ["Python", "Unix/Linux", "Cadence Virtuoso", "XML", "HTML", "CSV", "Ollama", "RAG", "Neo4j"]
    },
    {
        "company": "NTPC Limited",
        "role": "Summer IT Intern",
        "duration": "Jun 2025 – Jul 2025",
        "summary": "Built a software-driven thermal power plant equipment health monitoring prototype.",
        "details": [
            "Designed an end-to-end telemetry pipeline using FastAPI for near real-time ingestion of equipment data (temperature, pressure, vibration).",
            "Built a Python-based sensor simulator to emulate real-time telemetry for pipeline validation.",
            "Implemented basic statistical anomaly detection to flag abnormal equipment behavior.",
            "Integrated a React dashboard to visualize KPIs, trends, and alerts for proactive condition-based monitoring."
        ],
        "tech": ["Python", "FastAPI", "REST APIs", "SQLite", "React", "Time-Series Data"]
    },
    {
        "company": "Uflex Limited",
        "role": "Summer IT Intern",
        "duration": "Jun 2024 – Jul 2024",
        "summary": "Developed departmental web systems, inventory management modules, and a customer support chatbot.",
        "details": [
            "Built a customer-facing departmental website to reduce dependency on emails/calls.",
            "Designed an inventory management module to track stock and item availability.",
            "Integrated a rule-based chatbot for handling product, inventory, and support queries, reducing repetitive support load."
        ],
        "tech": ["Python", "Flask", "HTML", "CSS", "JavaScript", "SQLite", "Rule-based NLP"]
    }
]

PROJECTS = [
    {
        "title": "AI-Powered Resume Intelligence & Candidate Screening Platform (Elora Solutions)",
        "summary": "Built an end-to-end AI system to parse resumes, extract skills, match candidates with job descriptions, and rank applicants objectively.",
        "details": [
            "Implemented resume parsing (PDF/DOCX) and converted unstructured resumes into structured data.",
            "Used NLP + embeddings to compute candidate–job similarity and weighted scoring.",
            "Built recruiter dashboards for ranking, filtering, and candidate drill-down.",
            "Designed scalable API architecture for AI pipelines and matching services."
        ],
        "tech": ["Python", "Flask/FastAPI", "NLP", "Embeddings", "Cosine Similarity", "PostgreSQL/MySQL"]
    }
]

@app.route("/")
def dashboard():
    return render_template("dashboard.html", profile=PROFILE, kpis=KPIS)

@app.route("/experience")
def experience():
    return render_template("experience.html", experiences=EXPERIENCES)

@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)

@app.route("/contact")
def contact():
    return render_template("contact.html", profile=PROFILE)

@app.route("/skills")
def skills():
    return render_template("skills.html", skills=SKILLS)

if __name__ == "__main__":
    app.run(debug=True)