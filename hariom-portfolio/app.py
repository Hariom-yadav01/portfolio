import streamlit as st
from urllib.parse import quote

st.set_page_config(page_title="Hariom Yadav | Data & Software Engineer", page_icon="⌘", layout="wide")

# PERSONALIZE THESE VALUES BEFORE PUBLISHING
PROFILE = {
    "name": "Hariom Yadav",
    "headline": "Aspiring Data Engineer",
    "email": "your.email@example.com",
    "github": "https://github.com/your-github-username",
    "linkedin": "https://www.linkedin.com/in/your-linkedin-username/",
    "resume_url": "",
    "college": "Rustamji Institute of Technology (RIT), BSF Academy, Gwalior",
}

PROJECTS = [
    {"name": "Zomato AI-Powered Data Engineering Pipeline", "category": "Data Engineering", "status": "Capstone project", "summary": "A food-delivery analytics platform designed around Python ingestion, an AWS S3 data lake, Snowflake, dbt transformations, Airflow orchestration, data quality and AI-powered review and warehouse experiences.", "stack": ["Python", "AWS S3", "Snowflake", "SQL", "dbt", "Airflow", "OpenAI API"], "github": "", "demo": "", "impact": "Cloud data workflow · Medallion architecture"},
    {"name": "CineBook — Movie Ticket Reservation System", "category": "Full-Stack Development", "status": "Built project", "summary": "A full-stack Flask application for browsing movies, viewing theatre showtimes, selecting seats and managing bookings. Includes authentication, role-based admin functionality and relational booking models.", "stack": ["Python", "Flask", "PostgreSQL", "SQLAlchemy", "Flask-Login", "Bootstrap"], "github": "", "demo": "", "impact": "End-to-end booking workflow · Relational data modelling"},
    {"name": "Crop Yield Prediction", "category": "Machine Learning", "status": "Built project", "summary": "A machine-learning project focused on predicting crop yield from agricultural input data, demonstrating applied data preparation and predictive modelling.", "stack": ["Python", "Pandas", "Scikit-learn", "Machine Learning"], "github": "", "demo": "", "impact": "Applied machine learning · Agricultural data"},
    {"name": "RGPV College Resource Website", "category": "Web Development", "status": "Earlier project", "summary": "A frontend resource website concept to help students find previous-year question papers, syllabus material and notes through simple navigation and branch-wise organization.", "stack": ["HTML", "CSS", "JavaScript"], "github": "", "demo": "", "impact": "Academic resources · Frontend development"},
    {"name": "Tic Tac Toe Game", "category": "Web Development", "status": "Earlier project", "summary": "A browser-based two-player game with turn management, win/draw detection and restart functionality, built while learning JavaScript and DOM manipulation.", "stack": ["HTML", "CSS", "JavaScript"], "github": "", "demo": "", "impact": "JavaScript fundamentals · DOM interaction"},
]

st.markdown(r'''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#080b12;--panel:#101622;--text:#edf3fb;--muted:#9aa9bd;--blue:#65b8ff;--cyan:#62e3d0;--line:rgba(157,185,218,.15)}
html{scroll-behavior:smooth}.stApp{background:radial-gradient(ellipse at 80% 0%,rgba(33,104,164,.18),transparent 38%),var(--bg);color:var(--text);font-family:'Manrope',sans-serif}.block-container{max-width:1160px;padding-top:1.5rem;padding-bottom:4rem}header[data-testid="stHeader"]{background:rgba(8,11,18,.75)}#MainMenu,footer{visibility:hidden}
.navline{display:flex;justify-content:space-between;padding:12px 0 28px;border-bottom:1px solid var(--line);margin-bottom:42px}.brand{font-family:'DM Mono',monospace;color:var(--blue);font-size:17px;letter-spacing:1px}.navhint{color:var(--muted);font-size:12px;letter-spacing:1.8px}
.eyebrow,.meta,.section-kicker{font-family:'DM Mono',monospace;color:var(--cyan);font-size:11px;letter-spacing:2px;text-transform:uppercase}.hero{padding:45px 0 68px;animation:rise .85s ease both}.hero h1{font-size:clamp(42px,7vw,78px);line-height:1.04;letter-spacing:-4px;font-weight:800;margin:16px 0;color:var(--text)}.hero h1 span{background:linear-gradient(100deg,var(--blue),var(--cyan));-webkit-background-clip:text;background-clip:text;color:transparent}.hero-sub{font-size:clamp(18px,2.2vw,23px);color:#c1cede;margin:22px 0 14px}.hero-copy{max-width:730px;color:var(--muted);font-size:15px;line-height:1.9}.pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:8px 12px;margin:5px 6px 0 0;color:#c6d4e5;font-size:12px}
.section-kicker{margin:54px 0 8px}.section-heading{font-size:32px;font-weight:800;letter-spacing:-1px;margin:0 0 10px;color:var(--text)}.section-copy{color:var(--muted);line-height:1.8;font-size:14px;margin-bottom:22px}.panel{background:linear-gradient(145deg,rgba(19,29,43,.96),rgba(13,19,29,.96));border:1px solid var(--line);border-radius:18px;padding:23px;height:100%;transition:transform .25s ease,border-color .25s ease,box-shadow .25s ease;animation:rise .65s ease both}.panel:hover{transform:translateY(-6px);border-color:rgba(101,184,255,.55);box-shadow:0 18px 50px rgba(0,0,0,.22)}.project-title{font-size:19px;font-weight:800;color:var(--text);margin:10px 0}.project-desc{color:var(--muted);font-size:13px;line-height:1.8;min-height:90px}.tag{display:inline-block;background:rgba(101,184,255,.09);border:1px solid rgba(101,184,255,.16);color:#b9dcff;padding:5px 8px;border-radius:7px;font-size:10px;margin:4px 4px 0 0}.stat{font-size:25px;font-weight:800;color:var(--text)}.stat-label{font-size:11px;color:var(--muted);letter-spacing:1px;text-transform:uppercase}.timeline{border-left:1px solid rgba(98,227,208,.35);padding:2px 0 2px 20px;margin:12px 0}.timeline b{color:var(--text)}.timeline p{color:var(--muted);font-size:13px;line-height:1.8;margin:6px 0}.cta{background:linear-gradient(120deg,rgba(35,104,159,.22),rgba(36,151,142,.12));border:1px solid rgba(98,227,208,.22);border-radius:20px;padding:28px}.footer{border-top:1px solid var(--line);margin-top:60px;padding-top:22px;color:#78889d;font-size:12px}
.stButton>button,.stLinkButton>a{border-radius:10px!important;border:1px solid rgba(101,184,255,.45)!important;background:rgba(101,184,255,.10)!important;color:#d8edff!important;font-weight:700!important;transition:all .2s ease!important}.stButton>button:hover,.stLinkButton>a:hover{transform:translateY(-2px);background:rgba(101,184,255,.2)!important;border-color:var(--cyan)!important}.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]{background:#101824!important;color:var(--text)!important;border-color:var(--line)!important;border-radius:10px!important}label{color:#bdcadd!important}
@keyframes rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>''', unsafe_allow_html=True)

st.markdown('<div class="navline"><div class="brand">HY<span style="color:#edf3fb">/</span>PORTFOLIO</div><div class="navhint">DATA · SOFTWARE · ENGINEERING</div></div>', unsafe_allow_html=True)
st.markdown(f'''<div class="hero"><div class="eyebrow">✳ OPEN TO LEARNING & OPPORTUNITIES · INDIA</div><h1>Building with data.<br><span>Engineering what matters.</span></h1><div class="hero-sub">Hi, I'm {PROFILE['name']} — {PROFILE['headline']}.</div><div class="hero-copy">Computer Science student interested in building reliable data systems and practical software. I work across Python, SQL, backend development and modern data platforms, and enjoy turning real-world problems into useful applications.</div><div style="margin-top:23px"><span class="pill">Python</span><span class="pill">SQL</span><span class="pill">Data Engineering</span><span class="pill">Flask</span><span class="pill">Analytics</span></div></div>''', unsafe_allow_html=True)

c1,c2,c3=st.columns(3)
for col,big,small in [(c1,'01','Data Engineering focus'),(c2,'03+','Core project areas'),(c3,'B.Tech','Computer Science')]:
    with col: st.markdown(f'<div class="panel"><div class="stat">{big}</div><div class="stat-label">{small}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="section-kicker">01 / ABOUT</div><div class="section-heading">A little about me</div>',unsafe_allow_html=True)
a,b=st.columns([1.4,1])
with a:
    st.markdown(f'''<div class="panel"><p style="color:#c5d2e2;line-height:1.95;font-size:14px">I'm a B.Tech Computer Science & Engineering student at <b>{PROFILE['college']}</b>. My primary career direction is Data Engineering, supported by hands-on work in Python, SQL, databases and full-stack application development.</p><p style="color:#9aa9bd;line-height:1.9;font-size:13px">I value understanding the complete engineering workflow: how data is collected, modelled, transformed, tested and made useful to stakeholders. I am also strengthening my problem-solving and technical communication skills for engineering roles.</p></div>''',unsafe_allow_html=True)
with b:
    st.markdown('''<div class="panel"><div class="meta">CURRENT LEARNING TRACK</div><div class="timeline"><b>Data Engineering</b><p>Warehouse concepts, medallion architecture, orchestration and data quality.</p></div><div class="timeline"><b>Backend & Databases</b><p>Python, Flask, PostgreSQL, SQLAlchemy and application workflows.</p></div><div class="timeline"><b>AI + Data</b><p>LLM enrichment, retrieval-augmented generation and natural-language data access.</p></div></div>''',unsafe_allow_html=True)

st.markdown('<div class="section-kicker">02 / TOOLKIT</div><div class="section-heading">Skills & technologies</div><div class="section-copy">A practical toolkit spanning programming, databases, cloud data platforms and application development.</div>',unsafe_allow_html=True)
skill_groups=[('PROGRAMMING & QUERYING',['Python','SQL','JavaScript','HTML5','CSS3']),('DATA ENGINEERING',['Snowflake','dbt','Apache Airflow','AWS S3','ETL / ELT','Medallion Architecture','Dimensional Modelling','Data Quality']),('BACKEND & DATABASES',['Flask','PostgreSQL','SQLAlchemy','Flask-Login','REST APIs']),('ANALYTICS & AI',['Pandas','Excel','Statistics','OpenAI API','RAG','Text-to-SQL']),('TOOLS',['Git','GitHub','Docker fundamentals','Render','VS Code'])]
cols=st.columns(2)
for i,(group,skills) in enumerate(skill_groups):
    with cols[i%2]: st.markdown(f'<div class="panel" style="margin-bottom:14px"><div class="meta">{group}</div><div style="margin-top:12px">'+''.join(f'<span class="tag">{s}</span>' for s in skills)+'</div></div>',unsafe_allow_html=True)

st.markdown('<div class="section-kicker">03 / SELECTED WORK</div><div class="section-heading">Projects that show how I build</div><div class="section-copy">Explore projects by domain. Add your actual repository and live-demo URLs in the PROJECTS list at the top of app.py before publishing.</div>',unsafe_allow_html=True)
selected=st.selectbox('Filter projects',['All','Data Engineering','Full-Stack Development','Machine Learning','Web Development'],label_visibility='collapsed')
shown=[p for p in PROJECTS if selected=='All' or p['category']==selected]
for start in range(0,len(shown),2):
    pair=st.columns(2)
    for col,p in zip(pair,shown[start:start+2]):
        with col:
            tags=''.join(f'<span class="tag">{t}</span>' for t in p['stack'])
            st.markdown(f'''<div class="panel" style="margin-bottom:16px"><div class="meta">{p['category']} · {p['status']}</div><div class="project-title">{p['name']}</div><div class="project-desc">{p['summary']}</div><div style="margin:12px 0">{tags}</div><div style="font-size:11px;color:#62e3d0;margin-top:10px">↳ {p['impact']}</div></div>''',unsafe_allow_html=True)
            links=[(label,url) for label,url in [('GitHub',p['github']),('Live demo',p['demo'])] if url]
            if links:
                lcols=st.columns(len(links))
                for lc,(label,url) in zip(lcols,links):
                    with lc: st.link_button(label,url,use_container_width=True)
            else: st.caption('Add the real repository / demo URL in app.py.')

st.markdown('<div class="section-kicker">04 / EDUCATION</div><div class="section-heading">Education & development</div>',unsafe_allow_html=True)
st.markdown(f'''<div class="panel"><div class="meta">BACHELOR OF TECHNOLOGY</div><div class="project-title">B.Tech · Computer Science & Engineering</div><div style="color:#b8c7d9;font-size:14px">{PROFILE['college']}</div><p style="color:#8495aa;font-size:12px;margin-top:10px">Computer Science & Engineering · Student</p></div>''',unsafe_allow_html=True)

st.markdown('<div class="section-kicker">05 / CONTACT</div><div class="section-heading">Let\'s connect</div>',unsafe_allow_html=True)
st.markdown('<div class="cta"><div style="font-size:22px;font-weight:800;color:#edf3fb">Have a project, opportunity or technical discussion in mind?</div><p style="color:#aebed0;font-size:13px;line-height:1.8">I would be glad to connect and learn from meaningful engineering challenges.</p></div>',unsafe_allow_html=True)
with st.form('contact_form'):
    n1,n2=st.columns(2)
    with n1: sender=st.text_input('Your name')
    with n2: sender_email=st.text_input('Your email')
    message=st.text_area('Message',height=120)
    submitted=st.form_submit_button('Prepare email →')
    if submitted:
        if sender.strip() and sender_email.strip() and message.strip():
            subject=quote(f'Portfolio enquiry from {sender}')
            body=quote(f'Name: {sender}\nEmail: {sender_email}\n\n{message}')
            st.success('Your email draft is ready. Open it using the link below.')
            st.link_button('Open email draft',f"mailto:{PROFILE['email']}?subject={subject}&body={body}")
        else: st.warning('Please complete all three fields.')

s1,s2,s3=st.columns(3)
with s1: st.link_button('GitHub ↗',PROFILE['github'],use_container_width=True)
with s2: st.link_button('LinkedIn ↗',PROFILE['linkedin'],use_container_width=True)
with s3:
    if PROFILE['resume_url']: st.link_button('Resume ↗',PROFILE['resume_url'],use_container_width=True)
    else: st.caption('Add your resume URL in PROFILE.')
st.markdown(f'<div class="footer">© 2026 {PROFILE["name"]} · Built with Python & Streamlit.</div>',unsafe_allow_html=True)
