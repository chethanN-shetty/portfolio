"""Structured portfolio content sourced from Chethan N's resume."""

from dataclasses import dataclass


@dataclass(frozen=True)
class HighlightStat:
    """Key metric or credential displayed in the hero strip."""

    value: str
    label: str


@dataclass(frozen=True)
class Project:
    """Featured technical project."""

    title: str
    subtitle: str
    stack: tuple[str, ...]
    bullets: tuple[str, ...]
    github_url: str
    category: str
    architecture_note: str


@dataclass(frozen=True)
class ExperienceItem:
    """Work experience or internship entry."""

    role: str
    organization: str
    location: str
    period: str
    kind: str
    bullets: tuple[str, ...]


@dataclass(frozen=True)
class SkillGroup:
    """Grouped technical skills."""

    category: str
    items: tuple[str, ...]


@dataclass(frozen=True)
class EducationItem:
    """Academic credential."""

    degree: str
    institution: str
    period: str
    score: str


@dataclass(frozen=True)
class PortfolioData:
    """Complete portfolio profile."""

    name: str
    headline: str
    summary: str
    email: str
    phone: str
    location: str
    availability: str
    github_username: str
    github_url: str
    spoken_languages: tuple[str, ...]
    highlights: tuple[HighlightStat, ...]
    projects: tuple[Project, ...]
    experience: tuple[ExperienceItem, ...]
    skills: tuple[SkillGroup, ...]
    education: tuple[EducationItem, ...]
    certifications: tuple[str, ...]


PORTFOLIO = PortfolioData(
    name="Chethan N Shetty",
    headline="AI & Machine Learning | Python & LLM Systems",
    summary=(
        "AI and machine learning specialist (B.E. AI & ML, 2026) with hands-on experience "
        "building FastAPI backends, computer vision and time-series models, and LLM-agnostic "
        "agentic systems. Currently leading a data-annotation QA team, bringing a strong eye "
        "for data quality and model evaluation to ML pipelines. Comfortable taking ideas from "
        "data and model integration through to dependable APIs and deployment. "
        "Seeking a remote AI, Python, or LLM integration role."
    ),
    email="chethannagraj78@gmail.com",
    phone="+91-7892923975",
    location="Bangalore, India",
    availability="Open to Remote / Relocation",
    github_username="chethanN-shetty",
    github_url="https://github.com/chethanN-shetty",
    spoken_languages=("English", "Kannada", "Hindi"),
    highlights=(
        HighlightStat(value="~93%", label="Skin Lesion CNN Accuracy (ISIC 2020-2024)"),
        HighlightStat(value="FastAPI", label="Production ML & Agentic Backends"),
        HighlightStat(value="End-to-End", label="Data QA, Modeling, APIs & Deployment"),
        HighlightStat(value="Remote", label="Ready for Global AI & Python Teams"),
    ),
    projects=(
        Project(
            title="Resort AI Assistant",
            subtitle="AI-Driven Guest Support System",
            category="LLM & Agentic Systems",
            stack=("Python", "FastAPI", "PostgreSQL", "SQLAlchemy", "GenAI", "HTML/CSS"),
            bullets=(
                "Built an AI-powered assistant that converts natural-language guest queries into backend workflows via agent-based intent detection.",
                "Designed an LLM-agnostic chat architecture and automated ticket routing on FastAPI + PostgreSQL, enabling future swap-in of any LLM provider.",
            ),
            github_url="https://github.com/chethanN-shetty/Resort-AI-Assistant",
            architecture_note=(
                "Decouples intent classification and workflow routing from the underlying LLM provider "
                "using clean FastAPI service boundaries and SQLAlchemy persistence."
            ),
        ),
        Project(
            title="Smart Ambulance Risk Detection System",
            subtitle="Real-Time Patient Vitals Deterioration Service",
            category="Time-Series & Anomaly Detection",
            stack=("Python", "FastAPI", "REST APIs", "NumPy", "Pandas", "Matplotlib"),
            bullets=(
                "Built a real-time patient risk-detection service that flags early deterioration from time-series vitals.",
                "Implemented artifact-aware signal processing and trend-based anomaly detection to reduce false alerts; exposed risk score, anomaly flag, and confidence via a FastAPI endpoint.",
            ),
            github_url="https://github.com/chethanN-shetty/smart-ambulance-risk-detection",
            architecture_note=(
                "Filters sensor noise before computing rolling trend anomalies, returning structured "
                "risk score, anomaly flag, and confidence payloads over REST."
            ),
        ),
        Project(
            title="AI-Based Skin Cancer Detection using CNN",
            subtitle="Explainable Computer Vision Diagnostic Pipeline",
            category="Computer Vision & Deep Learning",
            stack=("Python", "TensorFlow", "Keras", "OpenCV", "ResNet50", "Grad-CAM"),
            bullets=(
                "Trained a CNN on the ISIC 2020-2024 dataset (~93% accuracy) to classify skin lesions, using ResNet50 transfer learning to cut training time.",
                "Built an automated preprocessing pipeline (resize, augment, normalize) and applied Grad-CAM for explainable predictions.",
            ),
            github_url="https://github.com/chethanN-shetty/Skin-Cancer-Detection-Using-CNN",
            architecture_note=(
                "Combines standardized OpenCV image preprocessing with ResNet50 transfer learning "
                "and Grad-CAM heatmaps so predictions remain visually interpretable."
            ),
        ),
    ),
    experience=(
        ExperienceItem(
            role="Full Stack Developer",
            organization="Connect2Future",
            location="Mysore, Karnataka",
            period="Sep 2025 – Nov 2026",
            kind="Experience",
            bullets=(
                "Developed and integrated RESTful APIs using Node.js and Express.js to handle application data and backend operations.",
                "Designed and managed MongoDB databases, including data modeling, CRUD operations, and database integration.",
                "Integrated Razorpay Payment Gateway API for secure online payment processing.",
                "Integrated AI-powered functionalities into applications to enhance automation, improve user experience, and provide intelligent features.",
                "Worked on frontend and backend integration to ensure seamless communication between application components.",
                "Identified, debugged, and resolved application issues to improve performance and functionality.",
                "Collaborated with team members to develop, test, and deliver application features based on project requirements.",
            ),
        ),
        ExperienceItem(
            role="Remote Intelligent Robotics & AI Integration Intern",
            organization="Ispark Solutions Pvt. Ltd",
            location="Remote",
            period="Internship",
            kind="Internship",
            bullets=(
                "Integrated artificial intelligence and robotics concepts to develop intelligent automation solutions, enabling real-time data processing and decision-making.",
                "Utilized Python, OpenCV, and computer vision techniques for object detection, image recognition, and data analysis.",
                "Explored robotics system integration, sensor data processing, and IoT-based technologies for remote monitoring and control.",
            ),
        ),
        ExperienceItem(
            role="AI Data Operations",
            organization="Awign Enterprises Pvt. Ltd",
            location="Bangalore",
            period="Internship",
            kind="Internship",
            bullets=(
                "Delivered high-quality AI datasets, coordinated workflow execution, maintained quality standards, solved production issues, and collaborated with cross-functional teams while building AI/ML projects.",
                "Reviewed annotation output for accuracy and consistency, cutting down labeling errors that would otherwise propagate into model training data.",
                "Resolved annotation ambiguities and coached annotators, then reported quality metrics and throughput to stakeholders.",
            ),
        ),
    ),
    skills=(
        SkillGroup("Languages", ("Python", "SQL", "JavaScript")),
        SkillGroup(
            "Backend & APIs",
            ("FastAPI", "REST APIs", "SQLAlchemy", "PostgreSQL", "SQLite", "Agent-based architecture"),
        ),
        SkillGroup(
            "AI & Machine Learning",
            (
                "TensorFlow",
                "Keras",
                "scikit-learn (basic)",
                "Transfer Learning (ResNet50)",
                "CNNs",
                "Time-Series & Anomaly Detection",
                "NLP basics",
                "Model Evaluation",
                "Grad-CAM / Explainability",
            ),
        ),
        SkillGroup(
            "LLM & Agents",
            (
                "LLM Integration",
                "Agent-based intent detection",
                "Prompt-driven workflow automation",
                "RAG concepts",
            ),
        ),
        SkillGroup(
            "Data & Quality",
            ("Pandas", "NumPy", "Matplotlib", "Data Annotation", "Data Preprocessing", "Quality Assurance"),
        ),
        SkillGroup("Frontend & Web", ("HTML", "CSS", "React.js", "Chart.js")),
        SkillGroup("DevOps, Platforms & Tools", ("CI/CD", "Docker", "Git", "GitHub", "Postman", "VS Code", "Salesforce DE")),
    ),
    education=(
        EducationItem(
            degree="B.E. — Artificial Intelligence & Machine Learning",
            institution="Sir Krishna Institute of Technology, Bangalore",
            period="2022 – 2026",
            score="7.5 CGPA",
        ),
    ),
    certifications=(
        "Artificial Intelligence and Machine Learning (TNS India Foundation)",
        "JPMorgan Chase SWE (Forage)",
        "Oracle Cloud Infra Foundations",
        "AI Foundations (Oracle)",
    ),
)
