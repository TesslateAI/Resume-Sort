"""
Resume Database Builder
Extracts structured data from 62 pages of OCR resume output and builds a CSV.
"""

import csv
import os

# Hardcoded extracted resume data from 62 pages of OCR output + image verification
resumes = [
    {
        "name": "Kareem Saifeldawla",
        "summary": "B.S. Computer Science student at UNC Charlotte with a concentration in Software Engineering and a minor in Computer Engineering. Chancellor's List and Dean's List honoree with experience as an Instructional Assistant and open-source project maintainer.",
        "email": "Not found",
        "phone": "Not found",
        "biggest_accomplishment": "Optimized memory footprint by 85% (500MB to 60MB) on DockTask open-source project through Timeline lifecycle management and garbage collection improvements."
    },
    {
        "name": "Sai Roshini Bevara",
        "summary": "Data Science junior at UNC Charlotte with minors in AI and Statistics. Hands-on experience through NASA Mission Concept Academy and technical projects in Python, data analysis, and statistical modeling.",
        "email": "sairoshinibevara@gmail.com",
        "phone": "984-837-1239",
        "biggest_accomplishment": "Participated in NASA Mission Concept Academy, conducting quantitative trade studies that improved system reliability by 15%."
    },
    {
        "name": "Nidhi Shah",
        "summary": "Software Engineer specializing in distributed systems and data integrity, pursuing M.S. in Computer Science at UNC Charlotte. Experienced in architecting scalable ETL pipelines and high-availability backend services with multiple internships.",
        "email": "nidhishah022003@gmail.com",
        "phone": "(704) 569-4008",
        "biggest_accomplishment": "Designed a Redis-backed distributed job queue processing 100K+ background jobs/day with token-bucket rate limiting sustaining 1K+ requests/min."
    },
    {
        "name": "Himanshi Shrivas",
        "summary": "Results-driven Software Engineer with 3+ years of experience at Capgemini using Java, Spring Boot, and microservices. Pursuing M.S. in Information Technology at UNC Charlotte with expertise in CI/CD automation and cloud-native architectures.",
        "email": "ghimanshishrivas3@gmail.com",
        "phone": "(704) 263-1718",
        "biggest_accomplishment": "1st Place in inter-college Data Analytics Project contest conducted by IBM; Top 10 in National Smart India Hackathon (Govt. of India)."
    },
    {
        "name": "Sam Hillier",
        "summary": "Data Science student at UNC Charlotte with minors in AI and Cognitive Science, transitioning to B.S. in Artificial Intelligence. Focused on API development, data pipelines, cloud-native AI deployment, and agentic workflows with internship at Precision E-Business Group.",
        "email": "hilliersmain@gmail.com",
        "phone": "(704) 995-5817",
        "biggest_accomplishment": "Built a production sentiment analysis dashboard (Community Pulse) processing 1,000+ records in under 1 second with full CI/CD deployment and 70/70 passing tests."
    },
    {
        "name": "Jacqueline Ayala Gomez",
        "summary": "B.S. Computer Science student at UNC Charlotte with a Software Engineering concentration. Bilingual (Spanish/English) with coursework spanning security, databases, OS, and human-centered computing.",
        "email": "jacquelineayalagomez@gmail.com",
        "phone": "(704) 345-1386",
        "biggest_accomplishment": "Developed a 2D RPG-style cat game that helps users budget their finances, featuring weekly/monthly expense reports, budget plans, and calendars."
    },
    {
        "name": "Rahul Bharadwaj Ramesh",
        "summary": "CS Graduate Student at UNC Charlotte and Senior Systems Engineer with 3+ years building cloud-based data and AI systems at EdgeVerse Systems (Infosys subsidiary). Strong background in AWS, scalable data pipelines, and ML/LLM system evaluation.",
        "email": "rahul.bharadwaj30@gmail.com",
        "phone": "+1 704-231-4343",
        "biggest_accomplishment": "Built an LLM-powered Natural Language to SQL system with schema-aware prompting that reduced SQL execution errors by 35% across 200+ benchmark queries."
    },
    {
        "name": "Issoufou Ibrahim",
        "summary": "Master of Cybersecurity student at UNC Charlotte with 7+ years Active Duty Air Force (Civil Engineer) and 2+ years Air National Guard reservist. Holds Active Secret Security Clearance, B.S. in Health Science and Cyber/Information Security, and CompTIA Security+.",
        "email": "ibrahim1517@yahoo.com",
        "phone": "(336) 992-4929",
        "biggest_accomplishment": "7+ years of Active Duty military service in the U.S. Air Force as Civil Engineer with current Active Secret Security Clearance."
    },
    {
        "name": "Holly Tran",
        "summary": "M.S. Computer Science student at UNC Charlotte specializing in AI engineering, privacy-preserving machine learning, and data-driven system design. Research Assistant with experience in geolocation privacy and genomic AI security.",
        "email": "linhhy99@gmail.com",
        "phone": "Not found",
        "biggest_accomplishment": "Conducted large-scale privacy-utility evaluations on 800,000+ Mecklenburg County voter records using the PRIVIC privacy-preserving geolocation framework."
    },
    {
        "name": "Vincent Ma",
        "summary": "Ph.D. student in Computing and Information Systems (Computer Science Track) at UNC Charlotte with a 4.0 GPA. Published researcher in AI-assisted medical imaging with papers in IEEE COMPSAC and IEEE SMC, and a CVPR 2025 demo.",
        "email": "Not found",
        "phone": "Not found",
        "biggest_accomplishment": "Published multiple IEEE papers and demonstrated at CVPR 2025 a novel diffusion-model-based framework for differentially private facial image obfuscation with provable privacy guarantees."
    },
    {
        "name": "Ryan Hillman",
        "summary": "B.S. Computer Science graduate from UNC Charlotte (Software, Systems & Networks) with 4+ years as a Consultant at Accenture working on NYCERS and Bank of America Pegasystems. Holds AWS, Azure, and Google Cloud certifications.",
        "email": "ryanhillman@gmail.com",
        "phone": "704-787-6680",
        "biggest_accomplishment": "Implemented Generative AI automation within Pegasystems at Bank of America to accelerate runtime recovery and improve uptime for enterprise systems."
    },
    {
        "name": "Jaswanth Rayaluri",
        "summary": "Security professional with expertise in penetration testing and vulnerability management, pursuing M.S. in Cybersecurity at UNC Charlotte. 4 years as Cybersecurity Engineer at Alstom conducting comprehensive pen tests across web apps, APIs, networks, and OT systems.",
        "email": "jrayalur@charlotte.edu",
        "phone": "Not found",
        "biggest_accomplishment": "Conducted comprehensive penetration tests across web applications, APIs, networks, and operational technology (OT) systems at Alstom for 4 years, including onsite client assessments."
    },
    {
        "name": "Jahnavi Varaganti",
        "summary": "Cybersecurity master's student at UNC Charlotte with hands-on SOC and security engineering experience. Experienced in SIEM detection engineering, incident response, and Python-based security automation from internship at Hala Infosec.",
        "email": "jahnavivaraganti15@gmail.com",
        "phone": "+1-980-718-9902",
        "biggest_accomplishment": "Engineered and tuned SIEM-based detection workflows across QRadar and LogRhythm as SOC Analyst Intern, developing Python scripts to automate log parsing and normalization."
    },
    {
        "name": "Charles Potter",
        "summary": "B.A. Computer Science student at UNC Charlotte with Human Centered Design concentration. Chancellor's List and Dean's List honoree. Previous career as Quick Lane Manager and Automotive Technician at Randy Marion Chevrolet with 10+ years experience.",
        "email": "brandonpotter9225@gmail.com",
        "phone": "(704) 498-7436",
        "biggest_accomplishment": "Developed a Java desktop application (Dealer LPO Organizer) using JavaFX, Maven, and Apache Derby to manage dealer-installed accessory tracking by vehicle VIN, with automated Python PDF parsing."
    },
    {
        "name": "Khyati Bhatewara",
        "summary": "B.S. Computer Science (Cybersecurity) and M.S. Cybersecurity student at UNC Charlotte. President and Treasurer of Women in CyberSecurity (WiCyS), Officer in 49th Security Division, and Enterprise Desktop Support at UNC Charlotte OneIT.",
        "email": "kbhatewa@charlotte.edu",
        "phone": "(919) 949-5374",
        "biggest_accomplishment": "Secured 1st place in Hack The Box CTF hosted by North Carolina National Guard at UNCC through collaborative problem-solving and technical analysis."
    },
    {
        "name": "Nikhil (Nik) Khot",
        "summary": "Data Science major (rising junior) at UNC Charlotte with 5+ years of Python experience. Active in research as an assistant on an archaeology and climate project, and holds Emerging Leaders Certification from Truist.",
        "email": "Nikhilkhot714@gmail.com",
        "phone": "(704) 490-7741",
        "biggest_accomplishment": "Working as a research assistant on an interdisciplinary archaeology, climate and community project combining 3D modeling, GIS, and remote sensing with traditional archaeological analysis."
    },
    {
        "name": "Pallavi Datla",
        "summary": "M.S. Computer Science student at UNC Charlotte with a perfect 4.0 GPA. Software Engineering Graduate Assistant and former Software Developer Intern with experience in backend optimization, RESTful APIs, and full-stack development.",
        "email": "pdatla@charlotte.edu",
        "phone": "704-965-2335",
        "biggest_accomplishment": "As Research Assistant on WilDash, processed 15,000+ WiFi records with optimized Django REST APIs and eliminated 10 hours of manual preprocessing per week through modular Python services."
    },
    {
        "name": "Sumiran Juthuga",
        "summary": "B.S. Computer Science student at UNC Charlotte with Cybersecurity concentration and 3.2 GPA. Involved in Leadership Fellows program with foundational skills in Python, JavaScript, HTML, and Java.",
        "email": "sumiranjuthuga@gmail.com",
        "phone": "(786) 553-4474",
        "biggest_accomplishment": "Created prototypes of the University Financial Aid page with improved features as part of Introduction to Human Centered Computing coursework."
    },
    {
        "name": "Mokshil Shah",
        "summary": "B.S. Computer Science student at UNC Charlotte with AI concentration and a 4.0 GPA. Chancellor's List honoree conducting research on MetaLens (NLP reading tool) as an OUR Research Scholar, and active in Charlotte AI Research Club.",
        "email": "mokshilc1@gmail.com",
        "phone": "(704) 307-6074",
        "biggest_accomplishment": "Working as an OUR Research Scholar with Professor Matin Yarmand on MetaLens, a reading tool that generates metaphor-based explanations for challenging interdisciplinary research texts."
    },
    {
        "name": "Alyush Patel",
        "summary": "B.S. Computer Science student at UNC Charlotte with Cybersecurity concentration and a 4.0 GPA (Junior Standing). ISC2 Certified in Cybersecurity, Python Certified Associate, and active in 49th Security Division and Charlotte AI Research.",
        "email": "alyushpat.334@gmail.com",
        "phone": "(732) 799-5514",
        "biggest_accomplishment": "Holds ISC2 CC (Certified in Cybersecurity) and PCAP Python Certified Associate credentials while maintaining a 4.0 GPA, and contributing to an AI Intelligent Tutor research project."
    },
    {
        "name": "Marvin Pearson III",
        "summary": "M.S. Data Science and Business Analytics student at UNC Charlotte. Former Division 1 football student-athlete at Elon University with professional football experience (NFL Atlanta Falcons minicamp, CFL, UFL). Transitioning into sports analytics and data science.",
        "email": "mpears30@charlotte.edu",
        "phone": "828-279-6380",
        "biggest_accomplishment": "Professional football career including NFL minicamp with Atlanta Falcons, CFL training camp with Winnipeg Blue Bombers, and First Team Defense All-CAA/All-American honors at Elon University."
    },
    {
        "name": "Raquel Alford",
        "summary": "Freshman B.S. Computer Science student at UNC Charlotte with a 3.0 GPA. Former BSU President and active in multiple extracurriculars. Participated in UNCC Hackathon building a gamified banking app for Gen Z.",
        "email": "Ralford4@Charlotte.edu",
        "phone": "443-895-2103",
        "biggest_accomplishment": "Collaborated with a team at the 2025 UNCC Hackathon to create an Android mobile gamified banking and financial-literacy money-management application for Gen Z users."
    },
    {
        "name": "Ahmed Ahmed",
        "summary": "B.S. Computer Science student at UNC Charlotte with a 3.82 GPA. Dean's List, Trust Scholars, and Chancellor's List honoree. Full Stack Web Development intern at Business Web Solutions with multiple projects including AI-powered tools.",
        "email": "hmada2405@gmail.com",
        "phone": "(980) 833-0317",
        "biggest_accomplishment": "Built CareerCraft AI, a full-stack GenAI career assistant using React, Node.js, and Gemini 2.5 Flash API that improved output relevance by ~85% and reduced manual writing time by ~70%."
    },
    {
        "name": "Heaven Addai",
        "summary": "B.S. Computer Science student at UNC Charlotte with Cybersecurity concentration, including a study abroad exchange at Kingston University London. Digital Identity Intern at TIAA with experience analyzing 10,000+ audit log entries.",
        "email": "addai.heaven@gmail.com",
        "phone": "(980) 358-1280",
        "biggest_accomplishment": "Analyzed 10,000+ audit log entries using Python and SQL at TIAA as Digital Identity Intern, identifying and escalating 20+ potential security risks."
    },
    {
        "name": "Sai Phanindra Kothuri",
        "summary": "M.S. Information Technology student at UNC Charlotte. Software Engineer at Societe Generale with 3 years of experience building enterprise applications using React, Spring Boot, and Java. Earned multiple Spot Awards.",
        "email": "saikothuri090@gmail.com",
        "phone": "+1 (201) 885-5862",
        "biggest_accomplishment": "Built a file comparator application at Societe Generale saving 45 hours weekly in testing time, and earned Spot Awards for Foreign Exchange Management UI and Java upgrade migration."
    },
    {
        "name": "Akshaya Konduru",
        "summary": "M.S. Cybersecurity student at UNC Charlotte with background as Junior Software Engineer at People Tech Group (General Motors client). Holds CompTIA Security+ and EC-Council Digital Forensics Essentials certifications.",
        "email": "kondurua1@gmail.com",
        "phone": "7042008222",
        "biggest_accomplishment": "WiCyS RSAC Scholarship Recipient for RSA Conference 2026, with hands-on experience in digital forensics, SIEM operations, and incident response."
    },
    {
        "name": "Sudeepta Bal",
        "summary": "M.S. Computer Science student at UNC Charlotte (3.88 GPA) with 6+ years as Procurement Consultant at Deloitte and SAP/Coupa SME at Accenture. Experience in enterprise data pipelines, SAP ABAP, and cloud computing.",
        "email": "sbal2911@charlotte.edu",
        "phone": "Not found",
        "biggest_accomplishment": "Spearheaded 5+ Coupa/SAP Ariba P2P platform initiatives at Deloitte, achieving over 80% first-pass deployment success while leading a 5-member team."
    },
    {
        "name": "Pranav Dulam",
        "summary": "M.S. Information Technology student at UNC Charlotte with interest in Cybersecurity. Hands-on experience in network security, log analysis, and threat detection through multiple cybersecurity lab projects.",
        "email": "pdulam@charlotte.edu",
        "phone": "(704) 073-4407",
        "biggest_accomplishment": "Developed TCP security and connection hijacking lab demonstrating SYN flood, TCP reset, session hijacking, and reverse shell exploitation with Wireshark traffic analysis."
    },
    {
        "name": "Avani Nippani",
        "summary": "Software Engineer at Bank of America with 4+ years of experience, pursuing M.S. in Computer Science (AI concentration) at UNC Charlotte. Built enterprise microservices, AML data testing pipelines, and AI-driven metadata platforms.",
        "email": "avaninippani@gmail.com",
        "phone": "(704) 491-2648",
        "biggest_accomplishment": "Built Oculus, an AI-driven metadata standardization and lineage discovery platform using FastAPI, GraphQL, Elasticsearch vector search, and Llama 3.2 with RAG workflow."
    },
    {
        "name": "Neha Krathipalli",
        "summary": "M.S. Information Technology student at UNC Charlotte (Emerging Technologies concentration) with experience as Application Developer at IBM India. Skilled in Python, Flask, ServiceNow, and AI/ML frameworks.",
        "email": "nkrathip@charlotte.edu",
        "phone": "(980) 886-2470",
        "biggest_accomplishment": "Awarded IBM Blue Points and Lead Appreciation for delivering a high-impact ServiceNow migration; published paper in IEEE Xplore on Online Job Portals."
    },
    {
        "name": "Lakshith Vutukuri",
        "summary": "B.S. Computer Science student at UNC Charlotte with experience in leadership at Alpha Kappa Psi and Telugu Student Association. Guest speaker on quantum computing and author of research paper on quantum error correction.",
        "email": "lakshithvutukuri@gmail.com",
        "phone": "+1 (510) 358-5457",
        "biggest_accomplishment": "Developed an automated UNCC course seat availability tracker by reverse-engineering Banner's internal API endpoints, with CSRF token handling and instant SMS/email alerts."
    },
    {
        "name": "Shreyash Dilip Thakre",
        "summary": "Software Engineer with 2 years at Persistent Systems building enterprise applications, RESTful APIs, and automated workflows. Pursuing M.S. Computer Science at UNC Charlotte, seeking Java developer roles.",
        "email": "sthakre@charlotte.edu",
        "phone": "+1 (704) 878-5463",
        "biggest_accomplishment": "Developed 29+ enterprise features for loan application platform at Persistent Systems, boosting operational efficiency by 8.4% and establishing 13+ Jenkins CI/CD jobs."
    },
    {
        "name": "Kunal Shah",
        "summary": "M.S. Computer Science student at UNC Charlotte (4.0 GPA) with professional experience as Framework Engineer at Quantiphi and Web Developer at RK Petroleum. Published researcher in AI and speech technology.",
        "email": "kunal.shah.0116@gmail.com",
        "phone": "(980) 899-2236",
        "biggest_accomplishment": "Published AI-driven handwriting-to-text conversion model with 92.6% accuracy in the 4th International Conference on Artificial Intelligence and Speech Technology (AIST) via IEEE, reducing manual grading time by 54%."
    },
    {
        "name": "Chanel Briggs",
        "summary": "Entry-level cybersecurity analyst with 3 years of combined internship and full-time experience at Wells Fargo supporting information security, cloud operations, and automation. Pursuing M.S. Computer Science at UNC Charlotte.",
        "email": "chanelbriggs24@gmail.com",
        "phone": "980-358-3281",
        "biggest_accomplishment": "Analyzed 100 application threat models at Wells Fargo as Cybersecurity Risk & Threat Analyst, improving application security posture and operational efficiency by 15%."
    },
    {
        "name": "Cam Peters",
        "summary": "M.S. General Math student (in progress) at UNC Charlotte with B.S. in Mathematics and Data Science minor. Research Assistant focused on machine learning/neural networks, and Machine Learning Research Intern at Oak Ridge Institute.",
        "email": "peters.cm29@gmail.com",
        "phone": "980-335-8889",
        "biggest_accomplishment": "Machine Learning Research Intern at Oak Ridge Institute for Science and Education, creating and modifying ML algorithms for bioeffect models using PyTorch."
    },
    {
        "name": "Taniyah Armstrong",
        "summary": "B.S. Computer Science student at UNC Charlotte with AI, Robotics & Gaming concentration and minors in Mathematics and Bioinformatics. Dean's List and Chancellor's List honoree with a 3.74 GPA.",
        "email": "tdarmstrong04@gmail.com",
        "phone": "(919) 521-1940",
        "biggest_accomplishment": "Engineered and evaluated machine learning models (Logistic Regression, Random Forest, LSTM) for large-scale game review sentiment analysis with NLP preprocessing and hyperparameter tuning."
    },
    {
        "name": "Shannah Smith",
        "summary": "B.S. Computer Science student at UNC Charlotte with AI, Robotics & Gaming concentration and a 3.2 GPA. Front-end intern experience and active member of Girls Who Code.",
        "email": "ssmith562@charlotte.edu",
        "phone": "(252) 370-6209",
        "biggest_accomplishment": "Designed and implemented responsive front-end components and assisted in building a functional mobile application as a Front-End Intern."
    },
    {
        "name": "Shailee Surti",
        "summary": "B.S. Computer Science student at UNC Charlotte with Cybersecurity concentration and a 3.25 GPA. Experience in digital forensics, network traffic analysis, and database design with Wireshark, FTK Imager, and Autopsy.",
        "email": "shailee0709@gmail.com",
        "phone": "(980) 331-2692",
        "biggest_accomplishment": "Conducted comprehensive digital forensics investigation lab series using FTK Imager, Autopsy, Zimmerman's Registry Explorer, and Arsenal Image Mounter for evidence recovery and analysis."
    },
]


def build_csv(data, output_path):
    """Write the resume data to a CSV file."""
    fieldnames = ["name", "summary", "email", "phone", "biggest_accomplishment"]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"CSV written to: {output_path}")
    print(f"Total resumes: {len(data)}")


def print_table(data):
    """Print the resume data in a readable console format."""
    separator = "=" * 120
    for i, person in enumerate(data, 1):
        print(separator)
        print(f"  #{i}  {person['name']}")
        print("-" * 120)
        print(f"  Email: {person['email']}")
        print(f"  Phone: {person['phone']}")
        print(f"  Summary: {person['summary']}")
        print(f"  Biggest Accomplishment: {person['biggest_accomplishment']}")
    print(separator)
    print(f"\nTotal unique individuals: {len(data)}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "resume_database.csv")

    print("=" * 120)
    print("  RESUME DATABASE - Extracted from 62 pages of OCR output")
    print("=" * 120)
    print()

    print_table(resumes)

    print()
    build_csv(resumes, csv_path)
