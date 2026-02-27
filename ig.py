import streamlit as st
import pandas as pd
import random
import sqlite3
import os
# Initialize session state variables
if "user_name" not in st.session_state:
    st.session_state.user_name = ""  # or None

# Now safe to access
if st.session_state.user_name:
    st.write(f"Welcome, {st.session_state.user_name}!")
else:
    st.write("Please log in.")


# ---------------- SESSION NAVIGATION ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ---------------- MODERN CSS ----------------
st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #141E30, #243B55);
    border-right: 3px solid #00f5ff;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* HERO TITLE */
.hero {
    font-size: 60px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #00f5ff, #ff00c8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* CARD STYLE */
.card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    transition: 0.4s;
    border: 1px solid rgba(255,255,255,0.1);
    cursor: pointer;
}

.card:hover {
    transform: translateY(-15px) scale(1.05);
    box-shadow: 0px 20px 40px rgba(0,0,0,0.6);
    border: 1px solid #00f5ff;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(90deg, #00f5ff, #ff00c8);
    border-radius: 30px;
    padding: 10px 25px;
    border: none;
    font-weight: bold;
    color: black;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.1);
}

/* REMOVE FOOTER */
footer {visibility: hidden;}

</style>
""", unsafe_allow_html=True)
import base64
from PIL import Image
import io

# ---------------- PROFILE SECTION ----------------

st.markdown("""
<style>

/* Profile Container */
.profile-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 40px;
}

/* Circle Avatar */
.avatar {
    width: 160px;
    height: 160px;
    border-radius: 50%;
    border: 4px solid #00f5ff;
    box-shadow: 0 0 25px #00f5ff;
    object-fit: cover;
}

/* Upload Box */
.upload-box {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.1);
}

</style>
""", unsafe_allow_html=True)

# Layout for circle + upload
col1, col2 = st.columns([2,1])

with col1:
    if st.session_state.user_name:
        st.markdown(f"""
        <h2 style='background: linear-gradient(90deg,#00f5ff,#ff00c8);
                   -webkit-background-clip: text;
                   -webkit-text-fill-color: transparent;'>
            👤 {st.session_state.user_name}'s Profile
        </h2>
        """, unsafe_allow_html=True)
    else:
        st.markdown("## 👤 User Profile")

    if "profile_image" not in st.session_state:
        st.session_state.profile_image = None

    if st.session_state.profile_image:
        st.image(st.session_state.profile_image, width=160)
    else:
        st.markdown("""
        <img src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png" class="avatar">
        """, unsafe_allow_html=True)

with col2:
    st.markdown("### 📤 Upload Profile Photo")
    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.session_state.profile_image = image
        st.success("Profile Updated Successfully!")


# ---------------- SIDEBAR ----------------
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/906/906175.png", width=100)
st.sidebar.title("CareerOS AI")

if st.sidebar.button("🏠 Home"):
    st.session_state.page = "Home"

if st.sidebar.button("📄 Resume Analyzer"):
    st.session_state.page = "Resume"

if st.sidebar.button("📊 Dashboard"):
    st.session_state.page = "Dashboard"

if st.sidebar.button("⚙ Admin Panel"):
    st.session_state.page = "Admin"

# ---------------- HOME PAGE ----------------
if st.session_state.page == "Home":

    st.markdown('<p class="hero">🚀 CareerOS AI</p>', unsafe_allow_html=True)
    st.markdown("### Your AI Powered Career Platform")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📄 Resume Analyzer"):
            st.session_state.page = "Resume"

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=80)
        st.subheader("AI Resume Scanner")
        st.write("Upload & analyze your resume instantly")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        if st.button("📊 Dashboard"):
            st.session_state.page = "Dashboard"

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image("https://cdn-icons-png.flaticon.com/512/1055/1055687.png", width=80)
        st.subheader("Skill Analysis")
        st.write("Track your growth & performance")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        if st.button("⚙ Admin Panel"):
            st.session_state.page = "Admin"

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image("https://cdn-icons-png.flaticon.com/512/190/190411.png", width=80)
        st.subheader("Admin Control")
        st.write("Manage users & platform data")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- RESUME PAGE ----------------
elif st.session_state.page == "Resume":
    st.title("📄 Resume Analyzer")
    st.write("Upload resume and analyze using AI.")
    if st.button("⬅ Back to Home"):
        st.session_state.page = "Home"

# ---------------- DASHBOARD PAGE ----------------
elif st.session_state.page == "Dashboard":
    st.title("📊 User Dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Users", "1,240+")
    col2.metric("Resumes", "3,800+")
    col3.metric("Success Rate", "92%")
    if st.button("⬅ Back to Home"):
        st.session_state.page = "Home"

# ---------------- ADMIN PAGE ----------------
elif st.session_state.page == "Admin":
    st.title("⚙ Admin Panel")
    st.write("Manage platform users and database.")
    if st.button("⬅ Back to Home"):
        st.session_state.page = "Home"


# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("career_os.db", check_same_thread=False)
cursor = conn.cursor()

# Accounts table (Login/Signup)
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT
)
""")

# Users profile table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_id INTEGER,
    name TEXT,
    degree TEXT,
    branch TEXT,
    semester INTEGER,
    cgpa REAL,
    skills TEXT,
    projects INTEGER,
    resume TEXT,
    FOREIGN KEY(account_id) REFERENCES accounts(id)
)
""")

# ---- AUTO FIX: Add account_id column if missing ----
cursor.execute("PRAGMA table_info(users)")
columns = [col[1] for col in cursor.fetchall()]

if "account_id" not in columns:
    cursor.execute("ALTER TABLE users ADD COLUMN account_id INTEGER")
    conn.commit()


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CareerOS AI",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.set_page_config(
    page_title="CareerOS AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM PROFESSIONAL UI ----------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0b1120 !important;
    border-right: 1px solid #1e293b;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* Titles */
h1, h2, h3 {
    color: #38bdf8 !important;
    font-weight: 700;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #06b6d4, #3b82f6);
    color: white;
    border-radius: 10px;
    padding: 0.6rem 1.2rem;
    border: none;
    font-weight: 600;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
}

/* Input boxes */
.stTextInput>div>div>input,
.stTextArea textarea,
.stSelectbox div,
.stNumberInput input {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 8px;
    border: 1px solid #334155;
}

/* Sliders */
.stSlider > div {
    color: #38bdf8 !important;
}

/* Cards */
div[data-testid="metric-container"] {
    background: #1e293b;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.4);
}

footer {visibility: hidden;}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE INIT ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "account_id" not in st.session_state:
    st.session_state.account_id = None
if "profile" not in st.session_state:
    st.session_state.profile = {}
if "aptitude_score" not in st.session_state:
    st.session_state.aptitude_score = None
if "coding_status" not in st.session_state:
    st.session_state.coding_status = "Not Attempted"
if "hr_status" not in st.session_state:
    st.session_state.hr_status = "Not Completed"
if "admin_logged" not in st.session_state:
    st.session_state.admin_logged = False


# ---------------- LOGIN SYSTEM ----------------
if not st.session_state.logged_in:
    st.title("🔐 CareerOS AI Login")
    login_tab, signup_tab = st.tabs(["Sign In", "Sign Up"])

    # -------- LOGIN --------
    with login_tab:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            cursor.execute(
                "SELECT * FROM accounts WHERE email=? AND password=?",
                (email, password)
            )
            user = cursor.fetchone()

            if user:
                st.session_state.logged_in = True
                st.session_state.account_id = user[0]
                st.session_state.user_name = user[1]  # 👈 ADD THIS LINE
                st.success("Login Successful")
                st.rerun()

            else:
                st.error("Invalid Credentials")

    # -------- SIGNUP --------
    with signup_tab:
        new_email = st.text_input("Create Email")
        new_pass = st.text_input("Create Password", type="password")

        if st.button("Register"):
            if new_email and new_pass:
                try:
                    cursor.execute(
                        "INSERT INTO accounts (email, password) VALUES (?, ?)",
                        (new_email, new_pass)
                    )
                    conn.commit()
                    st.success("Account Created. Please Login.")
                except:
                    st.error("Email already exists!")

    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚀 CareerOS AI")
st.sidebar.caption("AI Career Intelligence Platform")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Student Dashboard",
        "📄 Resume Intelligence",
        "🎯 Career Prediction",
        "🗺 Roadmap & Growth",
        "🎤 AI Interview Lab",
        "📊 Final Readiness Report",
        "🛠 Admin Panel"
    ]
)

# =====================================================
# ---------------- STUDENT DASHBOARD ----------------
# =====================================================
if menu == "🏠 Student Dashboard":

    st.title("👤 Student Profile Setup")

    name = st.text_input("Full Name")
    degree = st.selectbox("Degree", ["B.Tech", "BCA", "B.Sc", "MCA"])
    branch = st.selectbox("Branch", ["CSE","AI & ML","CS","EE","ECE","ME","CE","Data Science","IT","Others"])
    semester = st.slider("Current Semester",1,8,1)
    cgpa = st.slider("CGPA",5.0,10.0,7.0)
    skills = st.text_area("Skills")
    projects = st.number_input("Projects Completed",0,20,2)

    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if st.button("💾 Save Profile"):

        resume_path = None

        if resume_file:
            os.makedirs("resumes", exist_ok=True)
            resume_path = f"resumes/{resume_file.name}"
            with open(resume_path, "wb") as f:
                f.write(resume_file.getbuffer())

        st.session_state.profile = {
            "name": name,
            "degree": degree,
            "branch": branch,
            "semester": semester,
            "cgpa": cgpa,
            "skills": skills,
            "projects": projects,
            "resume": resume_path
        }

        cursor.execute("""
        INSERT INTO users (account_id, name, degree, branch, semester, cgpa, skills, projects, resume)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            st.session_state.account_id,
            name, degree, branch,
            semester, cgpa, skills,
            projects, resume_path
        ))

        conn.commit()

        st.success("Profile Saved Successfully")

# =====================================================
# ---------------- ADMIN PANEL ----------------
# =====================================================
elif menu == "🛠 Admin Panel":

    if not st.session_state.admin_logged:

        st.title("🔐 Admin Login")

        admin_user = st.text_input("Admin Username")
        admin_pass = st.text_input("Admin Password", type="password")

        if st.button("Login as Admin"):
            if admin_user == "Nareddy Pavani" and admin_pass == "1234":
                st.session_state.admin_logged = True
                st.success("Admin Login Successful")
                st.rerun()
            else:
                st.error("Invalid Admin Credentials")

    else:

        st.title("🛠 Admin Dashboard")

        cursor.execute("""
        SELECT users.id, accounts.email, users.name, users.degree,
               users.branch, users.semester, users.cgpa,
               users.skills, users.projects, users.resume
        FROM users
        JOIN accounts ON users.account_id = accounts.id
        """)

        data = cursor.fetchall()

        if data:
            df = pd.DataFrame(data, columns=[
                "ID","Email","Name","Degree",
                "Branch","Semester","CGPA",
                "Skills","Projects","Resume"
            ])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No student records found.")

        st.markdown("---")

        delete_id = st.number_input("Enter Student ID", step=1)

        if st.button("Delete Student"):
            cursor.execute("DELETE FROM users WHERE id=?", (delete_id,))
            conn.commit()
            st.success("Student Deleted Successfully")
            st.rerun()

        if st.button("🗑 Clear All Records"):
            cursor.execute("DELETE FROM users")
            conn.commit()
            st.success("All records deleted.")
            st.rerun()

        if st.button("🚪 Logout Admin"):
            st.session_state.admin_logged = False
            st.rerun()

# =====================================================
# ---------------- RESUME INTELLIGENCE ----------------
# =====================================================
elif menu == "📄 Resume Intelligence":

    st.title("📄 Resume Intelligence & ATS Analysis")

    if not st.session_state.profile:
        st.warning("Complete Student Dashboard first")
    else:
        col1, col2, col3 = st.columns(3)

        ats = random.randint(60, 90)
        credibility = random.randint(65, 92)
        keyword_score = random.randint(55, 88)

        col1.metric("ATS Score", f"{ats}%")
        col2.metric("Resume Credibility", f"{credibility}/100")
        col3.metric("Keyword Match", f"{keyword_score}%")

        st.markdown("---")

        if st.session_state.profile.get("resume"):
            st.subheader("📎 Uploaded Resume")

            with open(st.session_state.profile["resume"], "rb") as f:
                st.download_button(
                    label="Download Resume",
                    data=f,
                    file_name="Your_Resume.pdf",
                    mime="application/pdf"
                )
        else:
            st.info("No resume uploaded.")

# =====================================================
## =====================================================
# ---------------- CAREER PREDICTION ----------------
# =====================================================
elif menu == "🎯 Career Prediction":

    st.title("🎯 AI Career Prediction")

    if not st.session_state.profile:
        st.warning("Complete Student Dashboard first")
    else:
        branch = st.session_state.profile["branch"]
        cgpa = st.session_state.profile["cgpa"]
        projects = st.session_state.profile["projects"]
        skills = st.session_state.profile["skills"].lower()

        # ---------- BASE SCORE LOGIC ----------
        base_score = int((cgpa * 5) + (projects * 2))

        # ---------- BRANCH BASED ROLES ----------
        branch_roles = {

            "CSE": [
                "Software Engineer",
                "Backend Developer",
                "Full Stack Developer",
                "DevOps Engineer"
            ],

            "CS": [
                "System Engineer",
                "Software Developer",
                "Cyber Security Analyst",
                "Cloud Engineer"
            ],

            "AI & ML": [
                "Machine Learning Engineer",
                "Data Scientist",
                "AI Research Engineer",
                "NLP Engineer"
            ],

            "IT": [
                "Cloud Engineer",
                "Network Engineer",
                "DevOps Engineer",
                "System Administrator"
            ],

            "ECE": [
                "Embedded Systems Engineer",
                "VLSI Engineer",
                "IoT Engineer",
                "Communication Engineer"
            ],

            "EE": [
                "Power Systems Engineer",
                "Electrical Design Engineer",
                "Control Systems Engineer",
                "Maintenance Engineer"
            ],

            "ME": [
                "Mechanical Design Engineer",
                "Automobile Engineer",
                "Manufacturing Engineer",
                "Thermal Engineer"
            ]
        }

        roles = branch_roles.get(branch, [])

        prediction_data = []

        for role in roles:

            # Skill Boost Logic
            skill_boost = 0
            if "python" in skills or "java" in skills:
                skill_boost += 5
            if "machine learning" in skills or "ai" in skills:
                skill_boost += 7
            if "cloud" in skills or "aws" in skills:
                skill_boost += 5
            if "embedded" in skills:
                skill_boost += 6
            if "cad" in skills:
                skill_boost += 6

            match_percent = min(95, base_score + skill_boost + random.randint(5,15))

            prediction_data.append([role, f"{match_percent}%"])

        df = pd.DataFrame(prediction_data, columns=["Predicted Role", "Match %"])

        st.dataframe(df, use_container_width=True)

        # Top Role Highlight
        best_role = max(prediction_data, key=lambda x: int(x[1].replace("%","")))

        st.markdown("---")
        st.success(f"🏆 Best Career Match: {best_role[0]} ({best_role[1]})")

# ================= ROADMAP =================
elif menu == "🗺 Roadmap & Growth":

    st.title("🗺 Roadmap & Growth")

    if not st.session_state.profile:
        st.warning("Complete Student Dashboard first")
    else:
        sem = st.session_state.profile["semester"]
        branch = st.session_state.profile["branch"]

        # ---------------- BRANCH BASED ROADMAPS ----------------

        branch_roadmaps = {

            "CSE": {
                1: "Programming Basics (C/Python)",
                2: "Data Structures + Git",
                3: "DBMS + SQL + OOPS",
                4: "Web Development + Mini Project",
                5: "Advanced DSA + System Design",
                6: "Internship + Real Projects",
                7: "Competitive Coding + Mock Interviews",
                8: "Placement Preparation + Company Specific Prep"
            },

            "CS": {
                1: "Programming Fundamentals",
                2: "DSA + GitHub",
                3: "Operating Systems + DBMS",
                4: "Web/App Development",
                5: "Advanced Algorithms",
                6: "Internship + Open Source",
                7: "Mock Interviews",
                8: "Core CS Revision + Placements"
            },

            "AI & ML": {
                1: "Python + Math for ML",
                2: "Statistics + Linear Algebra",
                3: "Machine Learning Basics",
                4: "Deep Learning + Mini Projects",
                5: "NLP + Computer Vision",
                6: "ML Internship + Kaggle",
                7: "Model Deployment + MLOps",
                8: "AI Product Development + Placements"
            },

            "IT": {
                1: "Programming + Networking Basics",
                2: "Database + Web Basics",
                3: "Cloud Fundamentals",
                4: "Backend Development",
                5: "DevOps + Docker",
                6: "Cloud Internship",
                7: "System Design Basics",
                8: "Placement Preparation"
            },

            "ECE": {
                1: "Engineering Mathematics + C",
                2: "Digital Electronics",
                3: "Signals & Systems",
                4: "Microprocessors + Embedded Systems",
                5: "VLSI Basics + Communication Systems",
                6: "Core Internship (Embedded/VLSI)",
                7: "Core Subject Revision + Aptitude",
                8: "Core Company Preparation"
            },

            "ME": {
                1: "Engineering Mechanics",
                2: "Thermodynamics",
                3: "Fluid Mechanics",
                4: "Machine Design Basics",
                5: "CAD/CAE Tools",
                6: "Core Internship (Manufacturing/Design)",
                7: "GATE/Core Preparation",
                8: "Placement / Higher Studies Prep"
            },

            "EE": {
                1: "Engineering Mechanics",
                2: "Structural Analysis",
                3: "Geotechnical Engineering",
                4: "Environmental Engineering",
                5: "Transportation Engineering",
                6: "Site Internship",
                7: "Core Subject Revision",
                8: "Govt / Private Job Preparation"
            }

        }

        roadmap = branch_roadmaps.get(branch, {})

        data = [[f"Semester {s}", roadmap.get(s, "Skill Development")]
                for s in range(sem + 1, 9)]

        st.subheader(f"📌 Roadmap for {branch}")
        st.table(pd.DataFrame(data, columns=["Semester", "Focus Area"]))

        # ================= INTERNSHIPS =================
        st.markdown("---")
        st.subheader("💼 Internship Opportunities")

        st.markdown("""
        🔹 https://careers.google.com/students/  
        🔹 https://careers.microsoft.com/students/us/en  
        🔹 https://www.amazon.jobs/en/teams/internships-for-students  
        🔹 https://www.tcs.com/careers/internship  
        🔹 https://infyspringboard.onwingspan.com/  
        """)

        # ================= CERTIFICATIONS =================
        st.markdown("---")
        st.subheader("📜 Recommended Certifications")

        st.markdown("""
        ### 🎯 Software Engineer
        - DSA & Algorithms
        - System Design Basics
        - Git & GitHub
        - Java / Python Certification

        ### 📊 Data Analyst
        - Google Data Analytics
        - SQL Certification
        - Power BI
        - Advanced Excel

        ### 🤖 ML Engineer
        - Machine Learning Specialization
        - Deep Learning
        - TensorFlow Certification
        - AWS ML Specialty

        ### ☁ Cloud / Backend
        - AWS Cloud Practitioner
        - Microsoft Azure Fundamentals
        - Docker & Kubernetes
        - REST API Development
        """)
        # ================= CERTIFICATIONS =================
        st.markdown("---")
        st.subheader("📜 Recommended Certifications")

        branch_certifications = {

            "CSE": [
                "Data Structures & Algorithms Certification",
                "System Design Basics",
                "Java / Python Programming Certification",
                "Full Stack Web Development",
                "AWS Cloud Practitioner"
            ],

            "CS": [
                "Operating Systems Certification",
                "DBMS & SQL Certification",
                "Cyber Security Fundamentals",
                "Competitive Programming Certification",
                "Git & GitHub Professional"
            ],

            "AI & ML": [
                "Machine Learning Specialization",
                "Deep Learning Certification",
                "TensorFlow Developer Certificate",
                "Google Data Analytics",
                "AWS Machine Learning Specialty"
            ],

            "IT": [
                "Cloud Computing Certification",
                "Networking (CCNA)",
                "DevOps Certification",
                "Microsoft Azure Fundamentals",
                "Cyber Security Basics"
            ],

            "ECE": [
                "Embedded Systems Certification",
                "VLSI Design Certification",
                "MATLAB Programming",
                "IoT Certification",
                "Communication Systems Training"
            ],

            "ME": [
                "AutoCAD Certification",
                "SolidWorks Certification",
                "ANSYS / CAE Tools",
                "Industrial Safety Certification",
                "Six Sigma Certification"
            ],

            "CE": [
                "STAAD Pro Certification",
                "AutoCAD for Civil",
                "Quantity Surveying Certification",
                "Construction Project Management",
                "Environmental Engineering Training"
            ]
        }

        certs = branch_certifications.get(branch, [])

        for cert in certs:
            st.markdown(f"🔹 {cert}")

# =====================================================
# ---------------- AI INTERVIEW LAB ----------------
# =====================================================
elif menu == "🎤 AI Interview Lab":

    st.title("🎤 AI Interview Lab")

    if not st.session_state.profile:
        st.warning("Complete Student Dashboard first")
    else:
        tab1, tab2, tab3 = st.tabs(
            ["🧠 Aptitude (20 Questions)",
             "💻 Coding Test",
             "👔 HR Round"]
        )

        # ---------------- APTITUDE ----------------
        with tab1:

            questions = [
                ("5! = ?",["120","60","20","24"],"120"),
                ("LCM of 12 & 15?",["30","60","45","90"],"60"),
                ("25% of 480?",["100","120","150","160"],"120"),
                ("HCF of 36 & 48?",["6","12","18","24"],"12"),
                ("3/4 of 200?",["150","140","160","145"],"150"),
                ("Probability of head?",["1/2","1/3","1/4","2/3"],"1/2"),
                ("Average of 10,20,30?",["20","25","30","15"],"20"),
                ("7! = ?",["5040","720","40320","120"],"5040"),
                ("Speed 60km/hr distance 180km?",["2hr","3hr","4hr","5hr"],"3hr"),
                ("Next: 1,4,9,16?",["20","25","30","36"],"25"),
                ("Profit if CP=800 SP=920?",["10%","12%","15%","8%"],"15%"),
                ("CI 1000 at 10% for 2 years?",["210","200","220","215"],"210"),
                ("Next: 2,6,12,20?",["28","30","32","26"],"30"),
                ("Ratio 4:5 +2 each?",["6:7","5:6","7:8","8:9"],"6:7"),
                ("8 workers 6 days, 4 workers?",["10","12","14","16"],"12"),
                ("7P2 = ?",["42","21","49","14"],"42"),
                ("15% of 300 + 20% of 200?",["95","85","90","100"],"95"),
                ("If CAT=DBU, DOG=?",["EPH","FOG","EOH","EPG"],"EPH"),
                ("Train 100m in 5 sec speed?",["20m/s","25m/s","30m/s","15m/s"],"20m/s"),
                ("If A:B=3:4 B:C=2:5 A:C?",["3:10","6:20","3:5","6:5"],"3:10")
            ]

            score = 0
            answers = []

            for i,(q,opts,correct) in enumerate(questions):
                ans = st.radio(q, opts, key=f"apt_{i}")
                answers.append(ans)

            if st.button("Submit Aptitude"):
                for i in range(20):
                    if answers[i] == questions[i][2]:
                        score += 5
                st.session_state.aptitude_score = score
                st.success(f"Score: {score}/100")

        # ---------------- CODING ----------------
        with tab2:
            st.markdown("""
            Solve problem on:
            - https://leetcode.com  
            - https://www.codechef.com  
            - https://www.hackerrank.com  
            """)

            status = st.selectbox("Update Status",
                                  ["Not Attempted","Attempted","Solved Successfully"])

            if st.button("Save Coding Status"):
                st.session_state.coding_status = status
                st.success("Status Saved")

            st.info(f"Current Status: {st.session_state.coding_status}")

        # ---------------- HR ----------------
        with tab3:
            st.file_uploader("Introduce Yourself (MP4)", type=["mp4"])
            st.file_uploader("Explain Your Project (MP4)", type=["mp4"])
            st.file_uploader("Why Should We Hire You? (MP4)", type=["mp4"])

            if st.button("Submit HR Round"):
                st.session_state.hr_status = "Completed"
                st.success("HR Round Completed")

            st.info(f"HR Status: {st.session_state.hr_status}")

        st.markdown("---")
        st.subheader("Interview Summary")
        st.write("Aptitude:", st.session_state.aptitude_score)
        st.write("Coding:", st.session_state.coding_status)
        st.write("HR:", st.session_state.hr_status)

# =====================================================
# ---------------- FINAL READINESS ----------------
# =====================================================
elif menu == "📊 Final Readiness Report":

    st.title("📊 Final Placement Readiness")

    readiness = random.randint(65,95)
    st.metric("Overall Readiness", f"{readiness}%")

    if readiness > 85:
        st.success("Excellent! You are Industry Ready 🚀")
    elif readiness > 70:
        st.warning("Almost Ready 👍 Improve DSA & Projects")
    else:
        st.error("Needs Improvement ⚠ Work on fundamentals")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("© CareerOS AI – AI Career Intelligence Platform")
