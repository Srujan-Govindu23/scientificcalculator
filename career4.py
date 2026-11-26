import streamlit as st
import os
import streamlit.components.v1 as components


st.set_page_config(
    page_title="NextPath | After Class 10",
    page_icon="🧭",
    layout="wide",
)

COURSES = [
    {
        "id": "mpc",
        "category": "Subject groups",
        "code": "MPC · MATHEMATICS GROUP",
        "title": "Mathematics, Physics & Chemistry",
        "icon": "∑",
        "duration": "Usually Classes 11–12 · board-dependent",
        "overview": "For learners drawn to numbers, physical systems, experiments and how technology is designed.",
        "key": "Mathematics + Physics + Chemistry, usually with languages and electives.",
        "tags": "mathematics technology engineering science",
        "details": [
            "Study: mathematical reasoning, mechanics, electricity, chemical reactions, materials and laboratory work. Exact syllabus follows your board.",
            "Next study: engineering, computer science, architecture, mathematics, statistics, physics and data-related degrees. Entrance rules differ.",
            "Career directions: engineering, software, research, analytics, architecture and technical design.",
            "Good fit if: you enjoy problem-solving and are ready to practise maths regularly.",
            "Verify: required Class 12 subjects and marks for target courses, entrance exams and programme recognition.",
        ],
    },
    {
        "id": "bipc",
        "category": "Subject groups",
        "code": "BiPC · BIOLOGY GROUP",
        "title": "Biology, Physics & Chemistry",
        "icon": "✿",
        "duration": "Usually Classes 11–12 · board-dependent",
        "overview": "For learners curious about living systems, health, plants, animals and laboratory science.",
        "key": "Biology + Physics + Chemistry. Mathematics is not part of every version.",
        "tags": "biology health medicine botany zoology nursing pharmacy veterinary agriculture",
        "details": [
            "Study: biology and living systems, physics, chemistry and practical/lab work. Syllabus and electives vary by board.",
            "Next study: medicine, dentistry, pharmacy, nursing, veterinary science, agriculture, biotechnology, life sciences and allied health; each has distinct prerequisites.",
            "Career directions: doctor, dentist, pharmacist, nurse, physiotherapist, veterinarian, lab technologist and researcher.",
            "Good fit if: you like biology and can commit to detailed reading, practicals and, for some courses, entrance preparation.",
            "Verify: current entrance rules, Mathematics requirements for target courses, college approval and practical placements.",
        ],
    },
    {
        "id": "mbipc",
        "category": "Subject groups",
        "code": "MBiPC / MPCB · COMBINED SCIENCE",
        "title": "Mathematics + Biology",
        "icon": "＋",
        "duration": "Availability varies by school/board",
        "overview": "Includes both Mathematics and Biology with Physics and Chemistry, if your school or board offers it.",
        "key": "Broader subject exposure can mean a heavier timetable and exam load.",
        "tags": "mpcb combination science medical engineering mathematics biology",
        "details": [
            "Study: Mathematics, Biology, Physics and Chemistry plus required languages/subjects. Names vary by region.",
            "Next study: may include some maths-based and biology-based routes, but does not guarantee eligibility for every degree or entrance test.",
            "Good fit if: you have a clear reason to keep both fields open and understand the additional workload.",
            "Verify: that your school offers it, timetable/practical requirements, and written eligibility from target colleges and exam authorities.",
        ],
    },
    {
        "id": "mec",
        "category": "Subject groups",
        "code": "MEC · COMMERCE WITH MATHEMATICS",
        "title": "Mathematics, Economics & Commerce",
        "icon": "₹",
        "duration": "Usually Classes 11–12 · board-dependent",
        "overview": "For learners interested in money, markets, organisations and business decisions.",
        "key": "Mathematics + Economics + Commerce or a related business subject.",
        "tags": "business finance accounting management chartered accountant ca banking analytics",
        "details": [
            "Study: mathematical methods, economic systems and commerce topics such as accounting or business, depending on board.",
            "Next study: commerce, economics, finance, business administration, statistics and professional qualifications; eligibility varies.",
            "Career directions: accountant, auditor, economist, banker, financial analyst, business owner and operations manager.",
            "Good fit if: you enjoy numbers in real-world contexts and want to understand organisations.",
            "Verify: whether Mathematics is core/applied, college subject requirements and latest professional course rules.",
        ],
    },
    {
        "id": "cec",
        "category": "Subject groups",
        "code": "CEC · COMMERCE & CIVICS",
        "title": "Civics, Economics & Commerce",
        "icon": "▤",
        "duration": "Usually Classes 11–12 · board-dependent",
        "overview": "Combines business and economics with the study of government, citizenship and public life.",
        "key": "Civics/Political Science + Economics + Commerce, subject to local naming.",
        "tags": "business commerce accountancy law political science public administration management",
        "details": [
            "Study: civic institutions, public affairs, economic ideas and commerce/accounting or business topics.",
            "Next study: commerce, law, economics, political science, public administration, business and social science degrees.",
            "Career directions: legal work (after required law study), policy research, accounting, public administration, journalism and management.",
            "Good fit if: you like both organisations and society and enjoy discussing public and business systems.",
            "Verify: local subject names, Mathematics availability if useful later and target-course entrance criteria.",
        ],
    },
    {
        "id": "hec",
        "category": "Subject groups",
        "code": "HEC · HUMANITIES & SOCIAL SCIENCE",
        "title": "History, Economics & Civics",
        "icon": "◎",
        "duration": "Usually Classes 11–12 · board-dependent",
        "overview": "For learners interested in people, history, ideas, communities and how societies change.",
        "key": "History + Economics + Civics/Political Science, with board-specific electives.",
        "tags": "humanities social sciences law geography psychology media teaching public service",
        "details": [
            "Study: historical change, economic systems and civic/political institutions. Geography, psychology, sociology and languages may be electives.",
            "Next study: humanities/social science degrees, law, education, social work, media, public policy and public service routes.",
            "Career directions: teacher, lawyer (with further qualifications), journalist, researcher, social worker and public administrator.",
            "Good fit if: you enjoy reading, writing, discussion, evidence and understanding different perspectives.",
            "Verify: local subject availability and subject/entrance requirements for your intended degree.",
        ],
    },
    {
        "id": "diploma",
        "category": "Technical",
        "code": "POLYTECHNIC DIPLOMA · TECHNICAL",
        "title": "Diploma after Class 10",
        "icon": "⚙",
        "duration": "Often around 3 years · verify locally",
        "overview": "Applied, branch-focused study with classrooms, labs, workshops and technical projects.",
        "key": "Many state programmes admit after Class 10; admission and duration vary.",
        "tags": "hands-on mathematics technology polytechnic engineering computer civil electrical mechanical",
        "details": [
            "Branches may include civil, mechanical, electrical, electronics, computer, chemical, design and other technologies.",
            "Many full-time diplomas are around three years after Class 10; confirm the current state prospectus and branch details.",
            "Afterwards: technician work, apprenticeship, employment, further study or possible lateral degree entry where permitted.",
            "Check: state approval/affiliation, labs, faculty, total fees, placement evidence and written lateral-entry rules.",
            "Compared with ITI, a diploma is often broader and longer; review actual curricula rather than titles.",
        ],
    },
    {
        "id": "iti",
        "category": "Technical",
        "code": "ITI · TRADE TRAINING",
        "title": "Industrial Training Institute",
        "icon": "⚒",
        "duration": "Often 1–2 years · trade-dependent",
        "overview": "Practical training for a specific trade, with workshop tasks and occupational skills at the centre.",
        "key": "Learn a trade through instruction, demonstrations and supervised practice.",
        "tags": "hands-on iti trade ncvt electrician fitter mechanic welder refrigeration apprenticeship skills",
        "details": [
            "Trade examples: electrician, fitter, mechanic, welder, refrigeration/AC, computer operator and many others. Entry eligibility varies.",
            "Duration is trade-specific; many programmes are one or two years. Check the current official trade listing.",
            "Afterwards: trade testing, apprenticeship, technician work, self-employment or additional certification may be possible.",
            "Check: NCVT or state recognition, safety, tools, instructor capacity, credential, fees and employer links.",
            "Visit the workshop and speak with current learners before paying admission fees.",
        ],
    },
    {
        "id": "ttc",
        "category": "Skill & teaching",
        "code": "TTC / D.El.Ed · TEACHER EDUCATION",
        "title": "Teacher training pathway",
        "icon": "✎",
        "duration": "Usually after Class 12 · check state rules",
        "overview": "TTC is a region-specific label; elementary teacher education is usually a later step after meeting entry qualifications.",
        "key": "Generally not a direct course after Class 10; check higher-secondary and local rules.",
        "tags": "teaching humanities certificate deled elementary teacher education ncte",
        "details": [
            "TTC may mean Teacher Training Certificate or related terms. D.El.Ed is a commonly used elementary teacher education qualification; local names differ.",
            "Typical plan: complete required higher-secondary study, then apply to an approved teacher education programme if eligible.",
            "Afterwards: teacher eligibility tests and recruitment rules can apply, depending on state and level taught.",
            "Verify: current state education department notice, institution recognition (including NCTE where applicable), duration and recruitment qualifications.",
        ],
    },
    {
        "id": "vocational",
        "category": "Skill & teaching",
        "code": "VOCATIONAL · APPLIED SUBJECTS",
        "title": "Vocational & skill courses",
        "icon": "✦",
        "duration": "Varies by course and provider",
        "overview": "Applied subjects and short courses can build practical skills alongside school study or later training.",
        "key": "Course content, practical hours and recognised credentials matter more than the label.",
        "tags": "hands-on retail healthcare agriculture beauty design tourism information technology",
        "details": [
            "Areas may include IT, agriculture, retail, healthcare support, tourism, media, design, beauty and local sectors.",
            "Formats include school vocational subjects, short certificates and structured skill programmes. Entry ages and duration vary.",
            "Next steps may include further study, advanced certificates, apprenticeships or entry-level work.",
            "Verify: awarding body, assessment, practical facilities, fees, progression options and employer/college recognition.",
        ],
    },
]

RESOURCES = [
    ("🏛 Ministry of Education", "https://www.education.gov.in/"),
    ("⚙ NCVT MIS", "https://ncvtmis.gov.in/"),
    ("🔧 Apprenticeship India", "https://www.apprenticeshipindia.gov.in/"),
    ("₹ National Scholarship Portal", "https://scholarships.gov.in/"),
    ("🧭 National Career Service", "https://www.ncs.gov.in/"),
    ("✎ National Council for Teacher Education", "https://ncte.gov.in/"),
]

FAQS = [
    ("Is MPC better than BiPC?", "Neither is best for every student. Compare your interests with the subject prerequisites for the courses you may want later, and check those before choosing."),
    ("Does MBiPC guarantee access to medical and engineering courses?", "No. It may include Mathematics and Biology where offered, but each degree and entrance exam has its own eligibility rules. Confirm with the admissions authority."),
    ("Can I join TTC immediately after Class 10?", "In many places, teacher education requires higher secondary first. TTC terminology and entry rules vary; check your state education department and approved institutions."),
    ("What is the difference between a diploma and ITI?", "A polytechnic diploma is usually a broader technical programme in a branch; ITI training focuses on a particular trade. Duration, credentials and progression differ."),
    ("Can I change direction later?", "Often there are ways to change, but you may need prerequisites, bridge study, an entrance exam or extra time. Ask institutions about their current policies."),
]

st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(145deg, #f8faf8, #eaf2f1 56%, #f8f5ee); }
    [data-testid="stHeader"] { background: rgba(7, 54, 95, .96); }
    [data-testid="stHeader"] * { color: white; }
    .hero { padding: 1.5rem 1.7rem; border-radius: 12px; color: white;
        background: linear-gradient(120deg, #062f55, #0a4b83 58%, #286b79); }
    .hero h1 { color: white; font-size: clamp(2.2rem, 5vw, 3.4rem); margin: .25rem 0; }
    .hero p { color: #d7e6ef; }
    .eyebrow { color: #bce7d7 !important; font-size: .78rem; font-weight: 700;
        letter-spacing: .12em; text-transform: uppercase; }
    .info { padding: .8rem 1rem; border-left: 3px solid #e78369;
        border-radius: 4px; background: #eaf3ef; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: #ffffffd9; }
    a { color: #0a4b83; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <p class="eyebrow">Career &amp; study navigator · After Class 10</p>
      <h1>Your next step, made clearer.</h1>
      <p>Compare subject groups, technical diplomas, ITI trades and teacher education.
      Build a shortlist and compare your options side by side.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")
st.subheader("What would you like to explore?")
st.caption("Search by course, subject or career, or start with one of the interests below.")
search = st.text_input(
    "Search courses and careers",
    placeholder="Try MPC, biology, engineering, teaching...",
)

st.markdown("### Explore your options")
filter_col, interest_col = st.columns([1, 1])
with filter_col:
    category = st.radio(
        "Course category",
        ["All paths", "Subject groups", "Technical", "Skill & teaching"],
        horizontal=True,
    )
with interest_col:
    interest = st.selectbox(
        "Browse by interest",
        [
            "All interests",
            "Maths & technology",
            "Biology & health",
            "Business & finance",
            "Society & humanities",
            "Hands-on learning",
            "Teaching",
        ],
    )

interest_terms = {
    "Maths & technology": "mathematics technology engineering",
    "Biology & health": "biology health medicine nursing",
    "Business & finance": "business finance commerce accounting",
    "Society & humanities": "humanities social sciences law history civics",
    "Hands-on learning": "hands-on iti trade vocational technical",
    "Teaching": "teaching teacher education",
}
query = search.strip().casefold()
interest_query = interest_terms.get(interest, "").casefold()
visible_courses = [
    course
    for course in COURSES
    if (category == "All paths" or course["category"] == category)
    and (not query or query in " ".join(
        [course["code"], course["title"], course["overview"], course["key"], course["tags"], *course["details"]]
    ).casefold())
    and (not interest_query or any(
        term in " ".join([course["title"], course["tags"], course["overview"]]).casefold()
        for term in interest_query.split()
    ))
]
st.caption(f"{len(visible_courses)} pathway{'s' if len(visible_courses) != 1 else ''}")

selected = [
    course for course in COURSES
    if st.session_state.get(f"compare_{course['id']}", False)
]
for course in visible_courses:
    with st.container(border=True):
        title_col, check_col = st.columns([5, 1])
        with title_col:
            st.markdown(f"**{course['icon']} {course['code']}**")
            st.markdown(f"### {course['title']}")
        with check_col:
            st.checkbox(
                "Compare",
                key=f"compare_{course['id']}",
                disabled=(
                    len(selected) >= 3
                    and not st.session_state.get(f"compare_{course['id']}", False)
                ),
            )
        st.write(course["overview"])
        st.info(f"**Key information:** {course['key']}")
        st.caption(f"Duration: {course['duration']}")
        with st.expander("Subjects, next steps & what to check"):
            for detail in course["details"]:
                st.write(f"- {detail}")

if not visible_courses:
    st.info("No matches. Try a broader search such as “biology”, “business” or “technical”.")

selected = [
    course for course in COURSES
    if st.session_state.get(f"compare_{course['id']}", False)
]
if selected:
    st.divider()
    compare_col, clear_col = st.columns([4, 1])
    with compare_col:
        st.subheader(f"Shortlist · {len(selected)} of 3 selected")
    with clear_col:
        if st.button("Clear shortlist"):
            for course in COURSES:
                st.session_state[f"compare_{course['id']}"] = False
            st.rerun()
    comparison = {
        course["title"]: {
            "Duration": course["duration"],
            "Overview": course["overview"],
            "Key information": course["key"],
            "Course details": "\n".join(course["details"]),
        }
        for course in selected
    }
    st.dataframe(comparison, use_container_width=True)

st.divider()
st.header("Four checks before you apply")
st.write("Ask for details in writing and check with the relevant official authority.")
checks = st.columns(4)
for column, title, detail in zip(
    checks,
    ["Recognition", "Full cost", "Entry rules", "Progression"],
    [
        "Who awards the qualification? Is this institute approved for this course?",
        "Ask about tuition, exam fees, books, tools, travel, hostel and refunds.",
        "Confirm subjects, marks, age limits, entrance tests, documents and dates.",
        "Check what graduates can apply for and what additional study is needed.",
    ],
):
    with column:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.caption(detail)

st.header("Reliable starting points")
st.write("Deadlines and rules change. Verify the state, board and institution you plan to apply to.")
resource_columns = st.columns(3)
for index, (label, url) in enumerate(RESOURCES):
    with resource_columns[index % len(resource_columns)]:
        st.markdown(f"[{label} ↗]({url})")

st.header("Quick answers, no pressure")
for question, answer in FAQS:
    with st.expander(question):
        st.write(answer)

st.caption(
    "NextPath is a general career-awareness guide, not admissions advice. Course names, "
    "recognition, fees, eligibility and schemes change. Verify current details directly "
    "with official boards, state departments and institutions."
)
