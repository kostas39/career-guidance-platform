"""
Enriched career data: roadmaps and certifications for all 46 career paths.
Each entry keyed by career_id matches the careers table.
"""

from typing import TypedDict, List

class RoadmapPhase(TypedDict):
    phase: str          # "Foundation" | "Building Experience" | "Advancing"
    title: str
    steps: List[str]

class Certification(TypedDict):
    name: str
    provider: str
    level: str          # "Beginner" | "Associate" | "Professional" | "Expert"
    free: bool

class CareerEnrichment(TypedDict):
    roadmap: List[RoadmapPhase]
    certifications: List[Certification]


CAREER_DATA: dict[str, CareerEnrichment] = {

    # ─────────────────────────────────────────────────────────
    # TECHNOLOGY
    # ─────────────────────────────────────────────────────────

    "sw-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn programming fundamentals",
                "steps": [
                    "Master Python or JavaScript to an intermediate level",
                    "Understand data structures, algorithms, and Big-O notation",
                    "Learn version control with Git and GitHub",
                    "Build basic web pages with HTML & CSS",
                    "Complete a university module or online course in software engineering",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Ship real projects",
                "steps": [
                    "Build 3–5 portfolio projects and publish them on GitHub",
                    "Learn a backend framework (FastAPI, Django, Express, Spring)",
                    "Understand relational databases (PostgreSQL / MySQL) and basic SQL",
                    "Secure a placement year, internship, or freelance contract",
                    "Contribute to at least one open-source project",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and grow",
                "steps": [
                    "Learn system design and distributed systems concepts",
                    "Achieve proficiency in cloud deployment (AWS, Azure, or GCP)",
                    "Study CI/CD pipelines, containerisation (Docker), and Kubernetes",
                    "Target a mid-level role and aim for senior engineer within 3–5 years",
                    "Mentor junior developers to build leadership skills",
                ],
            },
        ],
        "certifications": [
            {"name": "AWS Certified Developer – Associate", "provider": "Amazon Web Services", "level": "Associate", "free": False},
            {"name": "Google Associate Cloud Engineer", "provider": "Google Cloud", "level": "Associate", "free": False},
            {"name": "Microsoft Azure Developer Associate (AZ-204)", "provider": "Microsoft", "level": "Associate", "free": False},
            {"name": "Oracle Certified Professional: Java SE", "provider": "Oracle", "level": "Professional", "free": False},
            {"name": "GitHub Foundations", "provider": "GitHub", "level": "Beginner", "free": True},
        ],
    },

    "data-sci-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build maths and coding skills",
                "steps": [
                    "Study statistics, probability, and linear algebra",
                    "Learn Python with NumPy, Pandas, and Matplotlib",
                    "Understand the data science workflow (CRISP-DM)",
                    "Complete online courses (Kaggle Learn, Coursera ML Specialisation)",
                    "Practice SQL for data querying",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Apply ML to real datasets",
                "steps": [
                    "Work through Kaggle competitions to benchmark your skills",
                    "Build end-to-end ML projects: data ingestion → model → deployment",
                    "Learn scikit-learn, XGBoost, and basic neural networks (Keras)",
                    "Intern or complete a dissertation project with real data",
                    "Publish findings on GitHub or a personal blog",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and deploy at scale",
                "steps": [
                    "Deep-dive into NLP, computer vision, or time-series forecasting",
                    "Learn MLOps practices: model versioning, monitoring, feature stores",
                    "Study cloud ML services (SageMaker, Vertex AI, Azure ML)",
                    "Target a senior data scientist or ML engineer role",
                    "Publish research or blog posts to build public credibility",
                ],
            },
        ],
        "certifications": [
            {"name": "IBM Data Science Professional Certificate", "provider": "IBM / Coursera", "level": "Beginner", "free": False},
            {"name": "Google Professional Data Engineer", "provider": "Google Cloud", "level": "Professional", "free": False},
            {"name": "AWS Certified Machine Learning – Specialty", "provider": "Amazon Web Services", "level": "Professional", "free": False},
            {"name": "Databricks Certified Associate Developer for Apache Spark", "provider": "Databricks", "level": "Associate", "free": False},
            {"name": "Kaggle Machine Learning Certificates", "provider": "Kaggle", "level": "Beginner", "free": True},
        ],
    },

    "web-dev-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Master the core web stack",
                "steps": [
                    "HTML5 semantics and accessibility fundamentals",
                    "CSS3, Flexbox, and CSS Grid for responsive layouts",
                    "JavaScript: ES6+, DOM manipulation, fetch API",
                    "Understand how browsers and HTTP work",
                    "Use Git for version control from day one",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build full-stack projects",
                "steps": [
                    "Learn React (or Vue/Svelte) for component-based frontends",
                    "Choose a backend stack (Node/Express or Python/FastAPI)",
                    "Understand REST APIs, JSON, and basic auth patterns",
                    "Deploy projects on Netlify, Vercel, or a VPS",
                    "Build a portfolio site that showcases 3–4 projects",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Go deeper into performance and scale",
                "steps": [
                    "Learn TypeScript for type-safe development",
                    "Study web performance: Core Web Vitals, lazy loading, CDNs",
                    "Explore Next.js / Nuxt for SSR and SSG patterns",
                    "Understand CI/CD pipelines and cloud hosting (AWS, Vercel, Azure)",
                    "Move into full-stack or front-end lead roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Meta Front-End Developer Certificate", "provider": "Meta / Coursera", "level": "Beginner", "free": False},
            {"name": "freeCodeCamp Responsive Web Design", "provider": "freeCodeCamp", "level": "Beginner", "free": True},
            {"name": "Google UX Design Certificate", "provider": "Google / Coursera", "level": "Beginner", "free": False},
            {"name": "JavaScript Algorithms and Data Structures", "provider": "freeCodeCamp", "level": "Beginner", "free": True},
        ],
    },

    "ux-des-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn design thinking and tools",
                "steps": [
                    "Understand human-centred design and the double diamond process",
                    "Learn Figma: components, auto-layout, and prototyping",
                    "Study UX heuristics (Nielsen's 10) and WCAG accessibility",
                    "Read foundational books: 'The Design of Everyday Things', 'Don't Make Me Think'",
                    "Analyse and critique real apps and websites",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on real user problems",
                "steps": [
                    "Conduct user interviews and usability tests",
                    "Build a UX case study portfolio (3 end-to-end projects)",
                    "Contribute to open-design communities or redesign existing products",
                    "Complete an internship or junior UX role",
                    "Collaborate with developers to understand implementation constraints",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead design strategy",
                "steps": [
                    "Develop a design system for a product or team",
                    "Learn quantitative UX: analytics, A/B testing, funnel analysis",
                    "Mentor junior designers and run design critiques",
                    "Move into senior UX, product design, or design lead roles",
                    "Speak at design meetups or publish UX articles",
                ],
            },
        ],
        "certifications": [
            {"name": "Google UX Design Professional Certificate", "provider": "Google / Coursera", "level": "Beginner", "free": False},
            {"name": "Interaction Design Foundation UX Designer", "provider": "IxDF", "level": "Associate", "free": False},
            {"name": "Nielsen Norman Group UX Certification", "provider": "NN/g", "level": "Professional", "free": False},
            {"name": "Figma Professional Certification", "provider": "Figma", "level": "Associate", "free": False},
        ],
    },

    "dev-ops-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn Linux and scripting",
                "steps": [
                    "Get comfortable with Linux (bash, file system, permissions, processes)",
                    "Learn Python or Bash scripting for automation",
                    "Understand networking basics: DNS, HTTP, TCP/IP, firewalls",
                    "Learn Git workflows (branching, pull requests, rebasing)",
                    "Set up a home lab or use free cloud tiers to experiment",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Master the DevOps toolchain",
                "steps": [
                    "Containerise applications with Docker",
                    "Orchestrate containers with Kubernetes (start with Minikube)",
                    "Build CI/CD pipelines with GitHub Actions, Jenkins, or GitLab CI",
                    "Infrastructure as Code with Terraform or Ansible",
                    "Intern or join a team as a junior DevOps / platform engineer",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Scale and secure infrastructure",
                "steps": [
                    "Implement observability: Prometheus, Grafana, distributed tracing",
                    "Design for reliability: SLOs, SLAs, incident response runbooks",
                    "Multi-cloud and hybrid-cloud architectures",
                    "Security hardening: secrets management, RBAC, network policies",
                    "Lead platform teams and set engineering standards",
                ],
            },
        ],
        "certifications": [
            {"name": "Certified Kubernetes Administrator (CKA)", "provider": "CNCF / Linux Foundation", "level": "Professional", "free": False},
            {"name": "AWS Certified DevOps Engineer – Professional", "provider": "Amazon Web Services", "level": "Professional", "free": False},
            {"name": "HashiCorp Certified: Terraform Associate", "provider": "HashiCorp", "level": "Associate", "free": False},
            {"name": "Docker Certified Associate (DCA)", "provider": "Docker", "level": "Associate", "free": False},
            {"name": "GitLab Certified CI/CD Associate", "provider": "GitLab", "level": "Associate", "free": False},
        ],
    },

    "cloud-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Understand cloud fundamentals",
                "steps": [
                    "Learn core cloud concepts: compute, storage, networking, IAM",
                    "Get a free-tier account on AWS, Azure, or GCP and explore the console",
                    "Study Linux system administration basics",
                    "Learn basic networking: VPCs, subnets, routing, load balancers",
                    "Earn a cloud practitioner / fundamentals certification",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Deploy and automate cloud workloads",
                "steps": [
                    "Provision infrastructure with Terraform",
                    "Deploy containerised apps on managed Kubernetes (EKS, AKS, GKE)",
                    "Implement logging, monitoring, and alerting pipelines",
                    "Design and implement CI/CD for cloud environments",
                    "Work in a cloud role (intern, junior cloud engineer, or SRE)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Architect for scale and cost",
                "steps": [
                    "Design multi-region, highly available architectures",
                    "Cloud cost optimisation: right-sizing, reserved instances, FinOps",
                    "Achieve professional-level certifications on your primary cloud",
                    "Lead cloud migration projects for on-premises workloads",
                    "Move into cloud architect or principal engineer roles",
                ],
            },
        ],
        "certifications": [
            {"name": "AWS Solutions Architect – Associate", "provider": "Amazon Web Services", "level": "Associate", "free": False},
            {"name": "Microsoft Azure Administrator (AZ-104)", "provider": "Microsoft", "level": "Associate", "free": False},
            {"name": "Google Professional Cloud Architect", "provider": "Google Cloud", "level": "Professional", "free": False},
            {"name": "AWS Solutions Architect – Professional", "provider": "Amazon Web Services", "level": "Professional", "free": False},
            {"name": "Certified Kubernetes Administrator (CKA)", "provider": "CNCF", "level": "Professional", "free": False},
        ],
    },

    "platform-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build infrastructure and tooling skills",
                "steps": [
                    "Learn Linux, shell scripting, and networking basics",
                    "Understand Kubernetes concepts: pods, deployments, services, ingress",
                    "Learn Infrastructure as Code with Terraform",
                    "Get comfortable with Docker and container registries",
                    "Study developer experience (DX) principles",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build internal developer platforms",
                "steps": [
                    "Implement golden-path templates and service catalogues",
                    "Set up GitOps workflows with ArgoCD or Flux",
                    "Build and maintain CI/CD pipelines used by other engineering teams",
                    "Implement observability stacks (Prometheus, Grafana, Jaeger)",
                    "Contribute to open-source cloud-native tools (CNCF ecosystem)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead platform strategy",
                "steps": [
                    "Design self-service infrastructure platforms (Backstage, Crossplane)",
                    "Define engineering standards, runbooks, and SLOs",
                    "Drive adoption of platform tooling across engineering teams",
                    "Multi-cluster Kubernetes and service mesh expertise (Istio/Linkerd)",
                    "Pursue staff engineer or principal platform engineer roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Certified Kubernetes Administrator (CKA)", "provider": "CNCF", "level": "Professional", "free": False},
            {"name": "Certified Kubernetes Application Developer (CKAD)", "provider": "CNCF", "level": "Associate", "free": False},
            {"name": "HashiCorp Certified: Terraform Associate", "provider": "HashiCorp", "level": "Associate", "free": False},
            {"name": "ArgoCD GitOps Fundamentals", "provider": "Codefresh / CNCF", "level": "Beginner", "free": True},
        ],
    },

    "sre-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Understand reliability engineering",
                "steps": [
                    "Read the Google SRE Book (free online) cover to cover",
                    "Learn Linux internals: processes, memory, I/O, networking",
                    "Python scripting for automation and tooling",
                    "Understand SLIs, SLOs, SLAs, and error budgets",
                    "Study incident management frameworks (on-call, postmortems)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Operate production systems",
                "steps": [
                    "Deploy and operate Kubernetes workloads in production",
                    "Set up Prometheus + Grafana + Alertmanager monitoring stacks",
                    "Implement distributed tracing with OpenTelemetry",
                    "Join on-call rotations and write blameless postmortems",
                    "Automate toil: eliminate repetitive operational tasks",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead reliability culture",
                "steps": [
                    "Design chaos engineering practices (Chaos Monkey, Litmus)",
                    "Architect for zero-downtime deployments and disaster recovery",
                    "Define platform-wide SLO frameworks",
                    "Mentor other engineers in reliability best practices",
                    "Pursue senior SRE or director of engineering reliability roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Certified Kubernetes Administrator (CKA)", "provider": "CNCF", "level": "Professional", "free": False},
            {"name": "AWS Certified SysOps Administrator", "provider": "Amazon Web Services", "level": "Associate", "free": False},
            {"name": "Google Cloud Professional DevOps Engineer", "provider": "Google Cloud", "level": "Professional", "free": False},
            {"name": "Prometheus Certified Associate (PCA)", "provider": "CNCF", "level": "Associate", "free": False},
        ],
    },

    "cyber-sec-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn security fundamentals",
                "steps": [
                    "Study networking: TCP/IP, DNS, HTTP(S), firewalls, VPNs",
                    "Learn Linux and Windows system administration",
                    "Understand the OWASP Top 10 web vulnerabilities",
                    "Practice on platforms like TryHackMe or Hack The Box",
                    "Learn Python for scripting and automation",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Apply offensive and defensive skills",
                "steps": [
                    "Learn penetration testing methodology (PTES, OWASP Testing Guide)",
                    "Work with tools: Nmap, Metasploit, Burp Suite, Wireshark",
                    "Understand SIEM tools (Splunk, Microsoft Sentinel)",
                    "Complete a cybersecurity internship or junior analyst role",
                    "Participate in CTF (Capture the Flag) competitions",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and lead security",
                "steps": [
                    "Specialise: penetration testing, incident response, cloud security, or GRC",
                    "Develop security programmes and policies for organisations",
                    "Lead red team / blue team exercises",
                    "Stay current with CVEs, threat intelligence, and zero-days",
                    "Aim for CISO, security architect, or principal roles",
                ],
            },
        ],
        "certifications": [
            {"name": "CompTIA Security+", "provider": "CompTIA", "level": "Beginner", "free": False},
            {"name": "Certified Ethical Hacker (CEH)", "provider": "EC-Council", "level": "Associate", "free": False},
            {"name": "Offensive Security Certified Professional (OSCP)", "provider": "Offensive Security", "level": "Professional", "free": False},
            {"name": "CISSP", "provider": "ISC²", "level": "Expert", "free": False},
            {"name": "CompTIA CySA+", "provider": "CompTIA", "level": "Associate", "free": False},
        ],
    },

    "ai-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build maths and deep learning basics",
                "steps": [
                    "Linear algebra, calculus, and probability for ML",
                    "Python: NumPy, Pandas, Matplotlib, scikit-learn",
                    "Understand neural networks, backpropagation, and gradient descent",
                    "Complete the fast.ai or deeplearning.ai specialisation",
                    "Implement classic models from scratch (linear regression, CNNs)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build and deploy AI systems",
                "steps": [
                    "Build projects in NLP (transformers, BERT, LLMs) or computer vision",
                    "Learn PyTorch or TensorFlow for model development",
                    "Deploy models as APIs with FastAPI and containerise with Docker",
                    "Explore MLOps: MLflow, DVC, model registries",
                    "Publish projects on GitHub with documentation and demos",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Research and scale AI products",
                "steps": [
                    "Fine-tune and deploy large language models (LLMs) with Hugging Face",
                    "Learn distributed training at scale (multi-GPU, FSDP, DeepSpeed)",
                    "Contribute to AI research or publish papers on arXiv",
                    "Work on production AI systems with millions of users",
                    "Pursue senior AI engineer, ML research engineer, or AI lead roles",
                ],
            },
        ],
        "certifications": [
            {"name": "TensorFlow Developer Certificate", "provider": "Google", "level": "Associate", "free": False},
            {"name": "AWS Certified Machine Learning – Specialty", "provider": "Amazon Web Services", "level": "Professional", "free": False},
            {"name": "deeplearning.ai Deep Learning Specialisation", "provider": "Coursera / deeplearning.ai", "level": "Associate", "free": False},
            {"name": "Hugging Face NLP Course", "provider": "Hugging Face", "level": "Associate", "free": True},
            {"name": "Google Professional ML Engineer", "provider": "Google Cloud", "level": "Professional", "free": False},
        ],
    },

    "data-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn data fundamentals",
                "steps": [
                    "SQL proficiency: complex queries, window functions, optimisation",
                    "Python for data manipulation (Pandas, PySpark basics)",
                    "Understand data warehousing concepts (star schema, dimensional modelling)",
                    "Learn about ETL vs ELT patterns",
                    "Get familiar with cloud storage (S3, Azure Data Lake, GCS)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build data pipelines",
                "steps": [
                    "Learn Apache Spark for large-scale data processing",
                    "Build pipelines with Airflow, dbt, or Prefect",
                    "Work with streaming data: Apache Kafka or AWS Kinesis",
                    "Deploy a data warehouse (Snowflake, BigQuery, or Redshift)",
                    "Internship or junior data engineer role",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Architect data platforms",
                "steps": [
                    "Design data mesh or lakehouse architectures",
                    "Implement data quality frameworks and observability (Great Expectations, Monte Carlo)",
                    "Optimise pipelines for cost and performance at petabyte scale",
                    "Lead data platform teams and set engineering standards",
                    "Pursue senior or staff data engineer roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Google Professional Data Engineer", "provider": "Google Cloud", "level": "Professional", "free": False},
            {"name": "Databricks Certified Data Engineer Associate", "provider": "Databricks", "level": "Associate", "free": False},
            {"name": "AWS Certified Data Analytics – Specialty", "provider": "Amazon Web Services", "level": "Professional", "free": False},
            {"name": "dbt Analytics Engineering Certification", "provider": "dbt Labs", "level": "Associate", "free": False},
            {"name": "Snowflake SnowPro Core", "provider": "Snowflake", "level": "Associate", "free": False},
        ],
    },

    "game-dev-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn game development basics",
                "steps": [
                    "Learn C# fundamentals (the language used in Unity)",
                    "Get comfortable with the Unity Editor: scenes, GameObjects, components",
                    "Understand game loops, physics engines, and collision detection",
                    "Build simple 2D games: Pong, Flappy Bird, platformer",
                    "Study game design principles: mechanics, dynamics, aesthetics",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Ship complete games",
                "steps": [
                    "Complete and publish 2–3 games on itch.io or the Unity Asset Store",
                    "Learn 3D modelling basics with Blender for simple assets",
                    "Implement audio, UI, and game-feel polish",
                    "Participate in game jams (Ludum Dare, Global Game Jam)",
                    "Collaborate with artists and designers in a small team",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and go professional",
                "steps": [
                    "Specialise in gameplay programming, graphics engineering, or tools development",
                    "Learn Unreal Engine (C++) as a second engine",
                    "Optimise games for memory, CPU, and GPU performance",
                    "Apply to studios or publish independently on Steam",
                    "Build a strong portfolio with commercial-quality demos",
                ],
            },
        ],
        "certifications": [
            {"name": "Unity Certified User: Programmer", "provider": "Unity Technologies", "level": "Beginner", "free": False},
            {"name": "Unity Certified Professional: Game Developer", "provider": "Unity Technologies", "level": "Professional", "free": False},
            {"name": "Unreal Online Learning Certificate", "provider": "Epic Games", "level": "Beginner", "free": True},
        ],
    },

    "mobile-dev-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Pick a platform and learn it",
                "steps": [
                    "Choose iOS (Swift + SwiftUI) or Android (Kotlin + Jetpack Compose)",
                    "Understand mobile UI patterns: navigation, lifecycle, state management",
                    "Learn how mobile apps consume REST APIs",
                    "Build 2–3 simple apps (weather, to-do, recipe finder)",
                    "Understand mobile-specific concerns: battery, offline, permissions",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Publish real apps",
                "steps": [
                    "Publish an app to the App Store or Google Play",
                    "Learn cross-platform development with React Native or Flutter",
                    "Integrate push notifications, local storage, and authentication",
                    "Implement analytics and crash reporting (Firebase, Sentry)",
                    "Internship or junior mobile developer role",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Scale and lead mobile development",
                "steps": [
                    "Implement CI/CD for mobile with Fastlane, Bitrise, or GitHub Actions",
                    "Performance profiling and memory optimisation",
                    "Architecture patterns: MVVM, Clean Architecture, modularisation",
                    "Lead a mobile team and define technical standards",
                    "Explore AR/ML on-device (Core ML, ML Kit) for differentiation",
                ],
            },
        ],
        "certifications": [
            {"name": "Google Associate Android Developer", "provider": "Google", "level": "Associate", "free": False},
            {"name": "Meta iOS Developer Professional Certificate", "provider": "Meta / Coursera", "level": "Beginner", "free": False},
            {"name": "Meta Android Developer Professional Certificate", "provider": "Meta / Coursera", "level": "Beginner", "free": False},
            {"name": "Flutter & Dart – The Complete Guide", "provider": "Udemy / Maximilian Schwarzmüller", "level": "Beginner", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # HEALTHCARE
    # ─────────────────────────────────────────────────────────

    "nurse-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as a registered nurse",
                "steps": [
                    "Complete a 3-year BSc Nursing (Adult, Mental Health, Child, or Learning Disabilities)",
                    "Pass the NMC registration to practise in the UK",
                    "Complete supervised clinical placements in hospitals and community settings",
                    "Develop core skills: vital signs, medication administration, patient assessment",
                    "Build communication and empathy skills with patients and families",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Develop clinical expertise",
                "steps": [
                    "Work in your chosen specialty: A&E, ICU, oncology, community nursing",
                    "Complete preceptorship programme in your first year post-qualification",
                    "Pursue postgraduate modules in your specialty area",
                    "Mentor student nurses on placement",
                    "Apply for band 6 (senior nurse) roles within 3–5 years",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise or move into leadership",
                "steps": [
                    "Qualify as an Advanced Nurse Practitioner (ANP) with a Master's",
                    "Or move into nursing management / ward manager roles",
                    "Pursue a Nurse Consultant or Clinical Nurse Specialist pathway",
                    "Research and publication to contribute to evidence-based practice",
                    "Consider a Non-Medical Prescribing qualification",
                ],
            },
        ],
        "certifications": [
            {"name": "NMC Registration (UK)", "provider": "Nursing & Midwifery Council", "level": "Professional", "free": False},
            {"name": "Basic Life Support (BLS)", "provider": "Resuscitation Council UK", "level": "Beginner", "free": False},
            {"name": "Advanced Life Support (ALS)", "provider": "Resuscitation Council UK", "level": "Associate", "free": False},
            {"name": "Non-Medical Prescribing (V300)", "provider": "University / NMC", "level": "Professional", "free": False},
        ],
    },

    "doctor-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Medical school and foundation training",
                "steps": [
                    "Complete a 5–6 year MBChB / MB BS degree (or a 4-year graduate entry course)",
                    "Pass USMLE Steps 1–3 (US) or MLA / PLAB (UK) licensing exams",
                    "Complete Foundation Year 1 & 2 (FY1/FY2) rotations across specialties",
                    "Develop clinical skills: history-taking, examination, practical procedures",
                    "Build portfolio with reflections, audits, and teaching experiences",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Core and specialty training",
                "steps": [
                    "Apply for Core Medical / Surgical Training (CMT/CST) programmes",
                    "Complete membership exams: MRCP, MRCS, MRCGP",
                    "Choose a specialty and secure a registrar training post",
                    "Conduct audits, QI projects, and present at clinical meetings",
                    "Develop sub-specialty interests through electives and research",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Consultant and leadership",
                "steps": [
                    "Complete specialty training and achieve CCT (Certificate of Completion of Training)",
                    "Apply for consultant posts and develop a specialist reputation",
                    "Contribute to medical education as a trainer or examiner",
                    "Pursue clinical leadership (medical director, clinical lead)",
                    "Engage in research, publications, or private practice",
                ],
            },
        ],
        "certifications": [
            {"name": "MRCP (Membership of the Royal Colleges of Physicians)", "provider": "Royal Colleges of Physicians", "level": "Professional", "free": False},
            {"name": "MRCS (Membership of the Royal Colleges of Surgeons)", "provider": "Royal Colleges of Surgeons", "level": "Professional", "free": False},
            {"name": "MRCGP (GP Membership)", "provider": "Royal College of GPs", "level": "Professional", "free": False},
            {"name": "Advanced Life Support (ALS)", "provider": "Resuscitation Council UK", "level": "Associate", "free": False},
        ],
    },

    "pharmacist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as a pharmacist",
                "steps": [
                    "Complete a 4-year MPharm degree accredited by the GPhC",
                    "Pass the GPhC Registration Assessment",
                    "Complete a 52-week pre-registration training year",
                    "Learn pharmacy law, clinical pharmacology, and drug interactions",
                    "Develop patient counselling and communication skills",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build clinical and specialist skills",
                "steps": [
                    "Work in community, hospital, or clinical pharmacy settings",
                    "Complete postgraduate diploma in clinical pharmacy",
                    "Develop a specialty: oncology, cardiology, critical care, or GP pharmacy",
                    "Engage in medication safety and medicines reconciliation programmes",
                    "Pursue an advanced pharmacy practitioner role",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead and specialise",
                "steps": [
                    "Qualify as an Independent Prescriber (IP)",
                    "Pursue Consultant Pharmacist or Clinical Pharmacist Practitioner status",
                    "Lead pharmacy departments or clinical governance programmes",
                    "Contribute to NICE guideline development or pharmaceutical research",
                    "Explore academic pharmacy: teaching and research",
                ],
            },
        ],
        "certifications": [
            {"name": "GPhC Registration (UK)", "provider": "General Pharmaceutical Council", "level": "Professional", "free": False},
            {"name": "Independent Prescribing (IP)", "provider": "RPS / University", "level": "Professional", "free": False},
            {"name": "Postgraduate Diploma in Clinical Pharmacy", "provider": "Various UK Universities", "level": "Professional", "free": False},
            {"name": "RPS Faculty Membership", "provider": "Royal Pharmaceutical Society", "level": "Expert", "free": False},
        ],
    },

    "physical-therapist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as a physiotherapist",
                "steps": [
                    "Complete a 3-year BSc Physiotherapy (HCPC-approved)",
                    "Build knowledge of anatomy, biomechanics, and exercise physiology",
                    "Complete clinical placements in MSK, neurological, and respiratory settings",
                    "Register with HCPC and CSP membership",
                    "Develop manual therapy and therapeutic exercise skills",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Develop clinical expertise",
                "steps": [
                    "Work in NHS, private practice, or sports settings",
                    "Pursue CPD courses in pilates, acupuncture, or manual therapy",
                    "Build specialist skills in MSK, neuro-rehab, or paediatrics",
                    "Support sports teams as a pitch-side physiotherapist",
                    "Apply for Band 6 senior physiotherapist roles",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Advanced practice or private business",
                "steps": [
                    "Complete an MSc in a specialist area",
                    "Qualify as an Extended Scope Practitioner (ESP) with injection therapy",
                    "Or open a private physiotherapy practice",
                    "Pursue First Contact Practitioner (FCP) in primary care",
                    "Become a clinical educator or research physiotherapist",
                ],
            },
        ],
        "certifications": [
            {"name": "HCPC Registration (UK)", "provider": "Health and Care Professions Council", "level": "Professional", "free": False},
            {"name": "MACP Membership (Advanced Clinical Practice)", "provider": "Manipulative Association of Chartered Physiotherapists", "level": "Expert", "free": False},
            {"name": "Sports Massage Certificate", "provider": "BTEC / STA", "level": "Beginner", "free": False},
            {"name": "Dry Needling / Acupuncture for Physiotherapists", "provider": "AACP / Various", "level": "Associate", "free": False},
        ],
    },

    "medical-researcher-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build scientific and research skills",
                "steps": [
                    "Undergraduate degree in biomedical science, biology, or a clinical subject",
                    "Learn research design: RCTs, observational studies, systematic reviews",
                    "Develop statistical analysis skills (SPSS, R, or Python)",
                    "Publish or co-author an undergraduate research project",
                    "Volunteer or work as a research assistant",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Complete doctoral training",
                "steps": [
                    "Secure a funded PhD or MRes position in a university or NHS trust",
                    "Learn advanced methods: genomics, proteomics, clinical trials",
                    "Present research at conferences and publish in peer-reviewed journals",
                    "Apply for postdoctoral fellowships (Wellcome Trust, MRC, NIHR)",
                    "Develop grant-writing skills",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead independent research",
                "steps": [
                    "Secure independent research funding as a principal investigator",
                    "Build and manage a research group",
                    "Collaborate with industry for translational and clinical research",
                    "Pursue a clinical academic career (combining clinical work and research)",
                    "Aim for Professor or Director of Research roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Good Clinical Practice (GCP) Certification", "provider": "NIHR / NRES", "level": "Beginner", "free": True},
            {"name": "ICH-GCP E6(R2) Training", "provider": "NIHR / ACRP", "level": "Beginner", "free": True},
            {"name": "Systematic Review Training (Cochrane)", "provider": "Cochrane Collaboration", "level": "Associate", "free": True},
            {"name": "Statistics for Clinical Research", "provider": "Coursera / edX", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # BUSINESS & FINANCE
    # ─────────────────────────────────────────────────────────

    "accountant-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study accounting principles",
                "steps": [
                    "Complete an accounting or finance degree (or AAT Level 3/4)",
                    "Learn double-entry bookkeeping and financial statement preparation",
                    "Master Excel: pivot tables, VLOOKUP, financial modelling",
                    "Understand tax law, VAT, and HMRC compliance basics",
                    "Start an ACA, ACCA, or CIMA professional qualification",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in practice or industry",
                "steps": [
                    "Join an accounting firm (Big 4 or mid-tier) as a trainee",
                    "Complete training contracts to fulfil professional qualification hours",
                    "Develop skills in audit, tax, or management accounts",
                    "Learn accounting software (Xero, Sage, QuickBooks)",
                    "Pass all exams and qualify as a chartered accountant",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Move into senior finance roles",
                "steps": [
                    "Specialise in corporate tax, forensic accounting, or financial reporting",
                    "Move into industry as a Finance Manager or Financial Controller",
                    "Pursue a CFO career path through FP&A and management reporting",
                    "Develop leadership and business partnering skills",
                    "Consider non-executive director roles or starting your own practice",
                ],
            },
        ],
        "certifications": [
            {"name": "ACA (Chartered Accountant)", "provider": "ICAEW", "level": "Professional", "free": False},
            {"name": "ACCA (Association of Chartered Certified Accountants)", "provider": "ACCA", "level": "Professional", "free": False},
            {"name": "CIMA (Chartered Management Accountant)", "provider": "CIMA", "level": "Professional", "free": False},
            {"name": "AAT Level 4 Professional Diploma", "provider": "AAT", "level": "Associate", "free": False},
            {"name": "CPA (Certified Public Accountant)", "provider": "AICPA", "level": "Professional", "free": False},
        ],
    },

    "financial-analyst-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build financial modelling skills",
                "steps": [
                    "Finance, economics, or accounting undergraduate degree",
                    "Advanced Excel: financial modelling, DCF, sensitivity analysis",
                    "Understand financial statements: P&L, balance sheet, cash flow",
                    "Learn valuation methods: DCF, comparables, precedent transactions",
                    "Study for CFA Level 1",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in finance and build deal experience",
                "steps": [
                    "Internship in investment banking, equity research, or corporate finance",
                    "Learn Bloomberg Terminal and financial data platforms",
                    "Build LBO and M&A financial models",
                    "Pass CFA Level 2",
                    "Join a graduate scheme at a bank, asset manager, or consultancy",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and move up",
                "steps": [
                    "Achieve the CFA Charter",
                    "Specialise in equity research, credit analysis, FP&A, or M&A",
                    "Move to associate or VP level in banking or asset management",
                    "Build a network of industry contacts and deal pipeline",
                    "Consider transitioning to buy-side (hedge fund, PE, VC)",
                ],
            },
        ],
        "certifications": [
            {"name": "CFA Charter (Level 1 → 2 → 3)", "provider": "CFA Institute", "level": "Expert", "free": False},
            {"name": "Financial Modelling & Valuation Analyst (FMVA)", "provider": "CFI", "level": "Associate", "free": False},
            {"name": "Bloomberg Market Concepts (BMC)", "provider": "Bloomberg", "level": "Beginner", "free": False},
            {"name": "CAIA (Alternative Investments)", "provider": "CAIA Association", "level": "Professional", "free": False},
        ],
    },

    "marketing-manager-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn marketing fundamentals",
                "steps": [
                    "Marketing, business, or communications degree",
                    "Understand the 4Ps, segmentation, targeting, and positioning",
                    "Learn digital marketing: SEO, PPC, email, social media, content",
                    "Get comfortable with Google Analytics and Meta Business Suite",
                    "Run a small personal project or volunteer campaign to apply skills",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Execute and manage campaigns",
                "steps": [
                    "Junior marketing or digital marketing role in a company or agency",
                    "Manage paid advertising budgets (Google Ads, Meta Ads)",
                    "Build and analyse campaign dashboards (Looker Studio, Power BI)",
                    "Develop copywriting and creative briefing skills",
                    "Achieve Google Ads and Analytics certifications",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead marketing strategy",
                "steps": [
                    "Move into Marketing Manager → Head of Marketing → CMO track",
                    "Develop go-to-market (GTM) strategy experience",
                    "Build brand strategy and manage creative agencies",
                    "Master marketing attribution and incrementality measurement",
                    "CIM Chartered Marketer status for credibility",
                ],
            },
        ],
        "certifications": [
            {"name": "Google Digital Marketing & E-commerce Certificate", "provider": "Google / Coursera", "level": "Beginner", "free": False},
            {"name": "Meta Social Media Marketing Professional Certificate", "provider": "Meta / Coursera", "level": "Beginner", "free": False},
            {"name": "CIM Diploma in Professional Marketing", "provider": "Chartered Institute of Marketing", "level": "Professional", "free": False},
            {"name": "HubSpot Marketing Software Certification", "provider": "HubSpot Academy", "level": "Beginner", "free": True},
            {"name": "Google Analytics Individual Qualification (GAIQ)", "provider": "Google", "level": "Associate", "free": True},
        ],
    },

    "hr-manager-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn HR fundamentals",
                "steps": [
                    "HR management, business, or psychology degree",
                    "Understand employment law, GDPR, and equality legislation",
                    "Learn recruitment processes: job design, interviewing, onboarding",
                    "Study performance management and employee relations",
                    "Start a CIPD Level 3 Foundation Certificate",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Develop generalist HR skills",
                "steps": [
                    "HR administrator or HR advisor role",
                    "Handle employee relations cases: grievances, disciplinaries",
                    "Manage payroll, benefits, and HR systems (Workday, SAP, BambooHR)",
                    "Complete CIPD Level 5 Associate Diploma",
                    "Lead a recruitment campaign or L&D initiative",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Strategic HR and leadership",
                "steps": [
                    "Achieve CIPD Level 7 Advanced Diploma for chartered status",
                    "Move into HR Business Partner or HR Director roles",
                    "Develop organisational design, culture, and change management skills",
                    "Build people analytics capability",
                    "Pursue CHRO (Chief People Officer) career path",
                ],
            },
        ],
        "certifications": [
            {"name": "CIPD Level 3 Foundation Certificate", "provider": "CIPD", "level": "Beginner", "free": False},
            {"name": "CIPD Level 5 Associate Diploma", "provider": "CIPD", "level": "Associate", "free": False},
            {"name": "CIPD Level 7 Advanced Diploma (Chartered MCIPD)", "provider": "CIPD", "level": "Expert", "free": False},
            {"name": "SHRM-CP (Society for Human Resource Management)", "provider": "SHRM", "level": "Professional", "free": False},
        ],
    },

    "prod-mgr-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build cross-functional skills",
                "steps": [
                    "Degree in business, computer science, engineering, or design",
                    "Learn the product development lifecycle: discovery, delivery, iteration",
                    "Study user research methods, journey mapping, and personas",
                    "Learn Agile/Scrum: stand-ups, sprint planning, retrospectives",
                    "Practice product thinking with case studies from top tech companies",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on real products",
                "steps": [
                    "Associate PM, junior PM, or APM programme at a tech company",
                    "Run product discovery: user interviews, A/B tests, data analysis",
                    "Write clear PRDs (product requirement documents) and user stories",
                    "Work closely with engineering and design to ship features",
                    "Build a track record of measurable product outcomes",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead product organisations",
                "steps": [
                    "Senior PM → Group PM → Director of Product → CPO",
                    "Develop product strategy and multi-year roadmaps",
                    "Build and mentor a team of PMs",
                    "Drive alignment across engineering, design, marketing, and sales",
                    "Develop commercial skills: P&L ownership, pricing, GTM strategy",
                ],
            },
        ],
        "certifications": [
            {"name": "Certified Scrum Product Owner (CSPO)", "provider": "Scrum Alliance", "level": "Associate", "free": False},
            {"name": "Product Management Certificate (Reforge)", "provider": "Reforge", "level": "Professional", "free": False},
            {"name": "Google Project Management Certificate", "provider": "Google / Coursera", "level": "Beginner", "free": False},
            {"name": "PSPO (Professional Scrum Product Owner)", "provider": "Scrum.org", "level": "Associate", "free": False},
            {"name": "Pragmatic Institute PMC Certification", "provider": "Pragmatic Institute", "level": "Professional", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # EDUCATION
    # ─────────────────────────────────────────────────────────

    "teacher-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Achieve Qualified Teacher Status",
                "steps": [
                    "Complete an undergraduate degree in your subject area",
                    "Train via PGCE (university-based) or School Direct programme",
                    "Pass the QTS (Qualified Teacher Status) requirements in England",
                    "Complete mandatory safeguarding and child protection training",
                    "Observe experienced teachers and develop your own teaching style",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Grow as a practitioner",
                "steps": [
                    "Complete the 2-year Early Career Teacher (ECT) programme",
                    "Develop differentiation skills for diverse learners (SEND, EAL, G&T)",
                    "Build classroom management strategies and behaviour frameworks",
                    "Take on extra responsibilities: form tutor, subject lead, pastoral care",
                    "Pursue evidence-based CPD through ResearchED and Teaching Schools",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead and specialise",
                "steps": [
                    "Apply for Head of Department, SENCO, or Assistant Head roles",
                    "Complete the NPQ (National Professional Qualification) for leadership",
                    "Consider Headship: NPQH (National Professional Qualification for Headship)",
                    "Or specialise: educational psychology, curriculum design, teacher training",
                    "Build a professional profile through blogging, research, or speaking",
                ],
            },
        ],
        "certifications": [
            {"name": "Qualified Teacher Status (QTS)", "provider": "DfE / Teaching Regulation Agency", "level": "Professional", "free": False},
            {"name": "PGCE (Postgraduate Certificate in Education)", "provider": "Universities / SCITT", "level": "Professional", "free": False},
            {"name": "NPQ in Leading Teaching (NPQLT)", "provider": "DfE-approved providers", "level": "Associate", "free": True},
            {"name": "NPQH (National Professional Qualification for Headship)", "provider": "DfE-approved providers", "level": "Expert", "free": True},
        ],
    },

    "professor-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build academic credentials",
                "steps": [
                    "First-class or 2:1 undergraduate degree in your discipline",
                    "Master's degree to deepen subject expertise",
                    "Apply for a fully funded PhD programme with a strong research proposal",
                    "Publish your first research article in a peer-reviewed journal",
                    "Present at academic conferences to build your research profile",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Postdoctoral research and early career",
                "steps": [
                    "Secure a postdoctoral research fellowship (1–3 years)",
                    "Apply for early-career lectureships (teaching-focused or research-focused)",
                    "Write and win competitive research grants (UKRI, ERC, Leverhulme)",
                    "Develop a distinctive research agenda and publication record",
                    "Supervise postgraduate students and build a research group",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Achieve professorial status",
                "steps": [
                    "Gain promotion to Senior Lecturer then Reader",
                    "Build an international research reputation through citations and collaborations",
                    "Secure significant grant income as principal investigator",
                    "Apply for a personal chair (Professor) at a university",
                    "Consider leadership: Head of Department, Dean, or VC track",
                ],
            },
        ],
        "certifications": [
            {"name": "PhD (Doctor of Philosophy)", "provider": "University", "level": "Expert", "free": False},
            {"name": "Fellow of the Higher Education Academy (FHEA)", "provider": "Advance HE", "level": "Professional", "free": False},
            {"name": "Senior Fellow of the Higher Education Academy (SFHEA)", "provider": "Advance HE", "level": "Expert", "free": False},
            {"name": "Fellowship of Relevant Learned Society (FRS, FBA, etc.)", "provider": "Royal Academies / Learned Societies", "level": "Expert", "free": False},
        ],
    },

    "school-counselor-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study psychology and counselling",
                "steps": [
                    "Undergraduate degree in psychology, counselling, or social work",
                    "Develop listening, empathy, and communication skills",
                    "Volunteer with young people: youth clubs, mentoring schemes, Childline",
                    "Complete a Level 3 counselling skills certificate",
                    "Study child development theories and adolescent psychology",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Qualify as a counsellor",
                "steps": [
                    "Complete a BACP-accredited Diploma in Counselling (Level 4/5)",
                    "Log supervised client hours (100+ for BACP accreditation)",
                    "Work in school, CAMHS, or youth mental health settings",
                    "Become familiar with SEMH (Social, Emotional, Mental Health) needs",
                    "BACP Individual Accreditation or BACP Accredited membership",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise in educational settings",
                "steps": [
                    "Master's in School Counselling or Educational Psychology",
                    "Develop expertise in trauma-informed practice, CBT for young people",
                    "Contribute to whole-school mental health strategies (Mental Health Lead role)",
                    "Supervise trainee counsellors",
                    "Consider Chartered Educational Psychologist pathway (via BPS)",
                ],
            },
        ],
        "certifications": [
            {"name": "BACP Individual Accreditation", "provider": "British Association for Counselling and Psychotherapy", "level": "Professional", "free": False},
            {"name": "Level 4 Diploma in Therapeutic Counselling", "provider": "CPCAB / NCFE", "level": "Associate", "free": False},
            {"name": "Mental Health First Aid (MHFA) England", "provider": "MHFA England", "level": "Beginner", "free": False},
            {"name": "Trauma-Informed Practice Certificate", "provider": "Various CPD providers", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # CREATIVE & ARTS
    # ─────────────────────────────────────────────────────────

    "graphic-designer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn design principles and tools",
                "steps": [
                    "Study visual design fundamentals: typography, colour theory, grid systems",
                    "Learn the Adobe Creative Suite (Illustrator, Photoshop, InDesign)",
                    "Understand brand identity: logo design, visual language, style guides",
                    "Analyse great design: study Behance, Dribbble, Brand New",
                    "Complete a degree in graphic design or a foundation in visual communication",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build a strong portfolio",
                "steps": [
                    "Build a portfolio of 8–10 diverse projects including branding, editorial, and digital",
                    "Freelance for small businesses or charities to gain real briefs",
                    "Work in a design studio or agency as a junior designer",
                    "Learn Figma for UI/digital design work",
                    "Enter design awards (D&AD New Blood, YCN) for recognition",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead design and build a reputation",
                "steps": [
                    "Progress to mid-weight, then senior designer",
                    "Develop Art Direction skills: concept, photography, campaign direction",
                    "Build a distinctive personal style and niche",
                    "Move into Creative Director or Design Lead roles",
                    "Consider setting up your own studio or freelance practice",
                ],
            },
        ],
        "certifications": [
            {"name": "Adobe Certified Professional", "provider": "Adobe", "level": "Associate", "free": False},
            {"name": "D&AD New Blood Award", "provider": "D&AD", "level": "Beginner", "free": False},
            {"name": "Google UX Design Certificate", "provider": "Google / Coursera", "level": "Beginner", "free": False},
            {"name": "Figma UI/UX Design Essentials", "provider": "Udemy / Various", "level": "Beginner", "free": False},
        ],
    },

    "writer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Develop your writing craft",
                "steps": [
                    "English, journalism, creative writing, or communications degree",
                    "Read widely across genres, styles, and formats",
                    "Write every day: blog, journal, or contribute to student publications",
                    "Learn SEO fundamentals: keyword research, on-page optimisation",
                    "Build a personal blog or portfolio site",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build clients and a portfolio",
                "steps": [
                    "Freelance for blogs, startups, and agencies",
                    "Work as a junior copywriter or content executive",
                    "Develop niche expertise: B2B tech, finance, health, or lifestyle writing",
                    "Learn content strategy and editorial calendar management",
                    "Understand CMS platforms (WordPress, Contentful, Webflow)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Become a content leader",
                "steps": [
                    "Senior content writer → Content Manager → Head of Content",
                    "Develop content strategy skills: audience research, funnel alignment",
                    "Learn to manage freelancers and commission content at scale",
                    "Develop a personal brand and thought leadership presence",
                    "Consider specialising in UX writing, technical writing, or scriptwriting",
                ],
            },
        ],
        "certifications": [
            {"name": "HubSpot Content Marketing Certification", "provider": "HubSpot Academy", "level": "Beginner", "free": True},
            {"name": "Google Digital Marketing Fundamentals", "provider": "Google", "level": "Beginner", "free": True},
            {"name": "SEO Fundamentals Course", "provider": "Semrush Academy", "level": "Beginner", "free": True},
            {"name": "Poynter News University Courses", "provider": "Poynter", "level": "Associate", "free": True},
        ],
    },

    "photographer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn photography fundamentals",
                "steps": [
                    "Master exposure: aperture, shutter speed, ISO, and the exposure triangle",
                    "Learn composition rules: rule of thirds, leading lines, framing",
                    "Get comfortable with post-processing in Lightroom and Photoshop",
                    "Study light: natural, artificial, studio lighting setups",
                    "Practise every day across different subjects and conditions",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Shoot real clients and build a portfolio",
                "steps": [
                    "Assist an established photographer to learn professional workflows",
                    "Build a portfolio across your chosen niche (wedding, portrait, commercial, editorial)",
                    "Develop a professional website and social media presence",
                    "Shoot for local businesses, events, and publications to build a client base",
                    "Learn the business side: contracts, invoicing, pricing, licensing",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Build a sustainable business",
                "steps": [
                    "Establish a clear niche and command premium rates in that area",
                    "License work to stock agencies (Getty, Shutterstock) for passive income",
                    "Pursue commercial photography with advertising and brand clients",
                    "Exhibit work in galleries or enter competitions (Taylor Wessing, Getty Open)",
                    "Teach workshops or create online courses",
                ],
            },
        ],
        "certifications": [
            {"name": "Adobe Certified Professional in Lightroom", "provider": "Adobe", "level": "Associate", "free": False},
            {"name": "BIPP Licentiate (LBIPP)", "provider": "British Institute of Professional Photography", "level": "Associate", "free": False},
            {"name": "BIPP Associate (ABIPP)", "provider": "British Institute of Professional Photography", "level": "Professional", "free": False},
        ],
    },

    "video-editor-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn editing software and storytelling",
                "steps": [
                    "Master Adobe Premiere Pro or DaVinci Resolve",
                    "Understand narrative editing: pacing, cuts, transitions, music sync",
                    "Learn colour grading fundamentals",
                    "Study audio mixing: levels, EQ, sound design basics",
                    "Film and edit personal projects to build instincts",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on real productions",
                "steps": [
                    "Assistant editor or editor at a production company, agency, or broadcaster",
                    "Build a showreel that demonstrates range and storytelling ability",
                    "Learn After Effects for motion graphics",
                    "Work across formats: social, brand films, documentaries, short films",
                    "Build relationships with directors and producers",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead post-production",
                "steps": [
                    "Progress to senior editor or lead post-production on larger projects",
                    "Develop expertise in a niche: documentary, branded content, drama",
                    "Understand VFX pipeline and work with VFX supervisors",
                    "Freelance at senior rates or join an in-house team as head of post",
                    "Consider directing as a natural career evolution",
                ],
            },
        ],
        "certifications": [
            {"name": "Adobe Certified Professional: Premiere Pro", "provider": "Adobe", "level": "Associate", "free": False},
            {"name": "DaVinci Resolve Certified Trainer", "provider": "Blackmagic Design", "level": "Professional", "free": False},
            {"name": "After Effects Motion Graphics", "provider": "School of Motion / Coursera", "level": "Associate", "free": False},
        ],
    },

    "musician-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Master your instrument and music theory",
                "steps": [
                    "Achieve Grade 8 (or equivalent) on your primary instrument",
                    "Study music theory: harmony, counterpoint, analysis",
                    "Learn a DAW (Ableton, Logic Pro, FL Studio) for production",
                    "Perform regularly: open mics, recitals, local venues",
                    "Study music history and diverse genres to broaden your palette",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build a performing and releasing career",
                "steps": [
                    "Record and release original music on Spotify, Apple Music, Bandcamp",
                    "Tour independently and build a live following",
                    "Collaborate with other musicians, producers, and songwriters",
                    "Learn music licensing, royalties (PRS, PPL), and the business side",
                    "Build a social media presence as an artist",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Sustain and diversify your career",
                "steps": [
                    "License music for sync (TV, film, games, ads) for income",
                    "Teach instruments or composition as a parallel income stream",
                    "Secure management, a booking agent, or a record deal",
                    "Perform at major festivals and headline tours",
                    "Explore session work, orchestral recording, or film scoring",
                ],
            },
        ],
        "certifications": [
            {"name": "ABRSM Grade 8+ and Diploma (DipABRSM)", "provider": "ABRSM", "level": "Professional", "free": False},
            {"name": "Berklee Online Music Production Certificate", "provider": "Berklee / Coursera", "level": "Associate", "free": False},
            {"name": "PRS for Music Membership", "provider": "PRS for Music", "level": "Beginner", "free": True},
            {"name": "Music Business Fundamentals", "provider": "Berklee Online / Coursera", "level": "Beginner", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # ENGINEERING
    # ─────────────────────────────────────────────────────────

    "mech-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study core engineering science",
                "steps": [
                    "Complete an accredited BEng or MEng in Mechanical Engineering",
                    "Develop proficiency in CAD software (SolidWorks, CATIA, AutoCAD)",
                    "Study thermodynamics, fluid mechanics, and materials science",
                    "Complete engineering labs and group design projects",
                    "Apply for summer internships or industrial placements",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in industry and develop skills",
                "steps": [
                    "Graduate engineer role in manufacturing, aerospace, automotive, or energy",
                    "Achieve Incorporated Engineer (IEng) status",
                    "Learn simulation software (ANSYS, MATLAB, Simulink)",
                    "Work on product development or manufacturing optimisation projects",
                    "Build knowledge of industry standards (BS, ISO, ASME)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Chartered status and leadership",
                "steps": [
                    "Complete an MEng or MSc and achieve Chartered Engineer (CEng) status via IMechE",
                    "Specialise: design, R&D, project management, manufacturing, or energy systems",
                    "Lead engineering teams and manage cross-functional projects",
                    "Apply for senior engineer or principal engineer roles",
                    "Contribute to engineering standards, publications, or IMechE committees",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Engineer (CEng) – IMechE", "provider": "Institution of Mechanical Engineers", "level": "Expert", "free": False},
            {"name": "Incorporated Engineer (IEng) – IMechE", "provider": "Institution of Mechanical Engineers", "level": "Professional", "free": False},
            {"name": "SolidWorks Certified Professional (CSWP)", "provider": "Dassault Systèmes", "level": "Professional", "free": False},
            {"name": "PMP – Project Management Professional", "provider": "PMI", "level": "Professional", "free": False},
        ],
    },

    "civil-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify in civil engineering",
                "steps": [
                    "Accredited BEng or MEng in Civil Engineering",
                    "Study structural analysis, geotechnics, hydraulics, and materials",
                    "Learn AutoCAD Civil 3D, Revit, or BIM tools",
                    "Complete site visits and understand construction processes",
                    "Graduate membership with ICE (AMICE)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on infrastructure projects",
                "steps": [
                    "Graduate civil engineer role with a consultancy, contractor, or public body",
                    "Work on projects: roads, bridges, drainage, rail, or buildings",
                    "Develop BIM Level 2 skills and digital engineering proficiency",
                    "Work toward Incorporated Engineer (IEng) status",
                    "Gain project management experience",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Chartered and project leadership",
                "steps": [
                    "Achieve Chartered Engineer (CEng) through ICE",
                    "Lead engineering design or delivery on major infrastructure programmes",
                    "Specialise: structural, transportation, water, or geotechnical engineering",
                    "Project Director or Technical Director career path",
                    "Engage with ICE policy, research, and mentoring",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Engineer (CEng) – ICE", "provider": "Institution of Civil Engineers", "level": "Expert", "free": False},
            {"name": "Incorporated Engineer (IEng) – ICE", "provider": "Institution of Civil Engineers", "level": "Professional", "free": False},
            {"name": "BIM Level 2 Certification", "provider": "RICS / BRE Academy", "level": "Associate", "free": False},
            {"name": "PRINCE2 Foundation & Practitioner", "provider": "Axelos / PeopleCert", "level": "Professional", "free": False},
        ],
    },

    "elec-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study electrical engineering fundamentals",
                "steps": [
                    "Accredited BEng or MEng in Electrical or Electronic Engineering",
                    "Master circuit analysis, signal processing, and electromagnetics",
                    "Learn MATLAB/Simulink and hardware description languages (VHDL/Verilog)",
                    "Complete electronics labs and embedded systems projects",
                    "Graduate IET membership (AMIET)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in electronics, power, or telecoms",
                "steps": [
                    "Graduate engineer at an energy, defence, semiconductor, or telecoms company",
                    "Work on PCB design, power systems, or embedded firmware development",
                    "Learn industry simulation tools (Cadence, LTspice, ANSYS Maxwell)",
                    "Apply for Incorporated Engineer (IEng) with IET",
                    "Develop knowledge of relevant standards (IEC, IEEE)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Chartered and specialised",
                "steps": [
                    "Achieve CEng through IET",
                    "Specialise: power systems, RF/microwave, control systems, or semiconductor design",
                    "Lead R&D or engineering design teams",
                    "Engage with IEEE or IET standards committees",
                    "Principal engineer, technical fellow, or CTO pathway",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Engineer (CEng) – IET", "provider": "Institution of Engineering and Technology", "level": "Expert", "free": False},
            {"name": "IEEE Senior Member / Fellow", "provider": "IEEE", "level": "Expert", "free": False},
            {"name": "Certified LabVIEW Developer (CLD)", "provider": "National Instruments", "level": "Professional", "free": False},
            {"name": "CompTIA Server+ / Network+", "provider": "CompTIA", "level": "Associate", "free": False},
        ],
    },

    "chem-eng-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study chemical engineering science",
                "steps": [
                    "Accredited BEng or MEng in Chemical Engineering",
                    "Study process thermodynamics, mass transfer, reaction engineering, and fluid flow",
                    "Learn process simulation software (Aspen HYSYS, PRO/II)",
                    "Complete process design projects and PFD / P&ID drawing",
                    "Graduate membership with IChemE (AMIChemE)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in chemical process industries",
                "steps": [
                    "Graduate engineer in oil & gas, pharma, food & beverage, or petrochemicals",
                    "Develop HAZOP and HAZID process safety skills",
                    "Gain experience in process optimisation, scale-up, and commissioning",
                    "Work toward IEng with IChemE",
                    "Develop HSE regulatory knowledge",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Chartered and process leadership",
                "steps": [
                    "Achieve CEng through IChemE",
                    "Specialise: process safety, biochemical engineering, environment & sustainability",
                    "Lead process design or operations improvement programmes",
                    "Contribute to IChemE technical communities and publications",
                    "Director of Engineering or Technical Director roles",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Engineer (CEng) – IChemE", "provider": "Institution of Chemical Engineers", "level": "Expert", "free": False},
            {"name": "Functional Safety Engineer (TÜV)", "provider": "TÜV Rheinland", "level": "Professional", "free": False},
            {"name": "NEBOSH National General Certificate", "provider": "NEBOSH", "level": "Associate", "free": False},
            {"name": "Aspen HYSYS Certified User", "provider": "AspenTech", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # SCIENCE
    # ─────────────────────────────────────────────────────────

    "biologist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build scientific foundations",
                "steps": [
                    "BSc in Biology, Biochemistry, or Biomedical Science",
                    "Laboratory techniques: PCR, microscopy, cell culture, gel electrophoresis",
                    "Statistical analysis using R or SPSS",
                    "Scientific writing and literature reviewing skills",
                    "Undergraduate research project with data collection and analysis",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Specialise through postgraduate work",
                "steps": [
                    "MSc or PhD in your specialist area (ecology, genetics, cell biology, etc.)",
                    "Publish research in peer-reviewed journals",
                    "Work as a research technician or laboratory analyst to fund further study",
                    "Develop bioinformatics skills (Python/R for biological data)",
                    "Present at biological sciences conferences",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead research or industry roles",
                "steps": [
                    "Postdoctoral fellowship in academia or industry R&D",
                    "Pursue research fellow, lecturer, or principal scientist roles",
                    "Or transition to industry: pharma, biotech, agri-science, or environmental consultancy",
                    "Build a grant-funded research programme",
                    "Engage with the Royal Society of Biology",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Biologist (CBiol) – RSB", "provider": "Royal Society of Biology", "level": "Professional", "free": False},
            {"name": "Laboratory Animal Science Certification (FELASA)", "provider": "FELASA", "level": "Associate", "free": False},
            {"name": "Bioinformatics Specialisation (Coursera)", "provider": "UC San Diego / Coursera", "level": "Associate", "free": False},
            {"name": "GCP Certification for Clinical Research", "provider": "NIHR", "level": "Beginner", "free": True},
        ],
    },

    "chemist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Master chemistry fundamentals",
                "steps": [
                    "BSc or MChem in Chemistry from an RSC-accredited programme",
                    "Develop laboratory skills: synthesis, spectroscopy, chromatography",
                    "Study organic, inorganic, and physical chemistry",
                    "Complete a research project in your final year",
                    "Learn statistical data analysis and laboratory data management",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Specialise in a chemistry field",
                "steps": [
                    "PhD in analytical, medicinal, polymer, or materials chemistry",
                    "Work as a chemist in pharma, agrochemistry, materials, or forensics",
                    "Learn Good Laboratory Practice (GLP) and regulatory environments",
                    "Develop computational chemistry skills (DFT, MD simulation)",
                    "Publish research and present at ACS or RSC conferences",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead chemistry programmes",
                "steps": [
                    "Chartered Chemist (CChem) through the RSC",
                    "Senior or principal chemist / research scientist roles",
                    "Lead R&D teams in pharma, specialty chemicals, or materials companies",
                    "Regulatory affairs: IND/NDA submissions (pharma) or REACH compliance (chemicals)",
                    "Academic research group leadership",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Chemist (CChem) – RSC", "provider": "Royal Society of Chemistry", "level": "Expert", "free": False},
            {"name": "MRSC Membership", "provider": "Royal Society of Chemistry", "level": "Associate", "free": False},
            {"name": "NEBOSH National General Certificate", "provider": "NEBOSH", "level": "Associate", "free": False},
            {"name": "GLP (Good Laboratory Practice) Certification", "provider": "OECD / Internal training", "level": "Beginner", "free": False},
        ],
    },

    "environmental-scientist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build environmental science skills",
                "steps": [
                    "BSc in Environmental Science, Geography, or Ecology",
                    "Develop fieldwork skills: sampling, survey methods, GPS, GIS",
                    "Learn environmental legislation: EIA, IPPC, Water Framework Directive",
                    "Gain data analysis skills with R, Python, or ArcGIS",
                    "Volunteer with conservation organisations or local wildlife trusts",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in consultancy or public sector",
                "steps": [
                    "Junior environmental consultant, ecologist, or EHO role",
                    "Conduct Phase 1 habitat surveys and Environmental Impact Assessments",
                    "Work with planning authorities, EA, or Natural England",
                    "Develop specialist skills: ecology, hydrology, contaminated land, or air quality",
                    "Graduate membership of CIEEM or CIWEM",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead environmental projects",
                "steps": [
                    "Chartered Environmentalist (CEnv) or Chartered Ecologist (CEcol)",
                    "Lead EIAs, biodiversity net gain assessments, or habitat management plans",
                    "Move into environmental management, sustainability, or ESG roles in industry",
                    "Senior consultant or technical director in an environmental consultancy",
                    "Policy and advocacy: work with NGOs, government, or international bodies",
                ],
            },
        ],
        "certifications": [
            {"name": "Chartered Environmentalist (CEnv)", "provider": "Society for the Environment", "level": "Expert", "free": False},
            {"name": "CIEEM Membership (MCIEEM)", "provider": "Chartered Institute of Ecology and Environmental Management", "level": "Professional", "free": False},
            {"name": "IEMA Certificate in Environmental Management", "provider": "IEMA", "level": "Associate", "free": False},
            {"name": "ArcGIS Professional Certification", "provider": "Esri", "level": "Professional", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # LEGAL
    # ─────────────────────────────────────────────────────────

    "lawyer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Complete legal education",
                "steps": [
                    "Law (LLB) degree or any degree plus GDL (Graduate Diploma in Law)",
                    "Develop legal research, analysis, and writing skills",
                    "Moot, debate, and participate in law clinics",
                    "Achieve strong A-level grades: English, history, or similar",
                    "Work experience at a law firm, barrister's chambers, or legal aid clinic",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Qualify and practice",
                "steps": [
                    "Complete the SQE (Solicitors Qualifying Examination) pathway via LPC/SQE prep",
                    "Secure a training contract at a solicitors' firm (2 years)",
                    "Or for barrister: Bar Practice Course (BPC) + pupillage (12 months)",
                    "Qualify as a solicitor or barrister and build case experience",
                    "Develop a specialism: commercial, criminal, family, employment, or IP law",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Progress to partnership or senior roles",
                "steps": [
                    "Associate → Senior Associate → Partner track at a law firm",
                    "Develop a client base and business development skills",
                    "Consider in-house counsel roles at corporations",
                    "Pursue KC (King's Counsel) status for barristers",
                    "Judicial appointment, academia, or legal technology as alternative paths",
                ],
            },
        ],
        "certifications": [
            {"name": "SQE1 & SQE2 (Solicitors Qualifying Examination)", "provider": "Solicitors Regulation Authority", "level": "Professional", "free": False},
            {"name": "Bar Practice Course (BPC)", "provider": "BPTC providers / Inns of Court", "level": "Professional", "free": False},
            {"name": "CILEX Membership (Chartered Legal Executive)", "provider": "CILEX", "level": "Professional", "free": False},
            {"name": "LLM (Master of Laws)", "provider": "University", "level": "Expert", "free": False},
        ],
    },

    "paralegal-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Develop legal knowledge and skills",
                "steps": [
                    "Law degree, paralegal studies diploma, or CILEX qualification",
                    "Develop legal research skills: Westlaw, LexisNexis, BAILII",
                    "Learn document management, bundling, and case administration",
                    "Understand legal terminology across practice areas",
                    "Volunteer at a Citizens Advice Bureau or law clinic",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in a legal environment",
                "steps": [
                    "Paralegal role at a solicitors' firm, barristers' chambers, or in-house legal team",
                    "Develop competence in a practice area: conveyancing, litigation, corporate, or crime",
                    "Learn case management software (Clio, Leap, or firm-specific systems)",
                    "Study for CILEX Level 3 or 6 qualifications",
                    "Take on file management and client contact responsibilities",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Progress or qualify as a solicitor",
                "steps": [
                    "Achieve Senior Paralegal status and manage junior staff",
                    "Use paralegal experience toward qualifying as a solicitor via SQE",
                    "Or pursue CILEX Chartered Legal Executive status",
                    "Specialise and become a subject-matter expert",
                    "Move into legal operations, compliance, or legal tech roles",
                ],
            },
        ],
        "certifications": [
            {"name": "CILEX Level 3 Certificate for Paralegals", "provider": "CILEX", "level": "Beginner", "free": False},
            {"name": "CILEX Level 6 Professional Higher Diploma", "provider": "CILEX", "level": "Professional", "free": False},
            {"name": "National Paralegal Certificate (NALP)", "provider": "National Association of Licensed Paralegals", "level": "Associate", "free": False},
            {"name": "SQE Preparation Courses", "provider": "BARBRI / BPP / University of Law", "level": "Professional", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # SOCIAL SERVICES & PSYCHOLOGY
    # ─────────────────────────────────────────────────────────

    "social-worker-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as a social worker",
                "steps": [
                    "Approved BA or MA in Social Work (BASW/HCPC-approved)",
                    "Complete 200 days of practice placements in two different settings",
                    "Study social work theory, law, ethics, and safeguarding",
                    "Develop communication, advocacy, and report-writing skills",
                    "Register with Social Work England (SWE) upon qualification",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build statutory and specialist experience",
                "steps": [
                    "Newly Qualified Social Worker (NQSW) programme in your first year",
                    "Work in children's or adults' social care (statutory, voluntary, or private)",
                    "Develop assessment skills: child protection, safeguarding adults, mental health",
                    "Build knowledge of the legal frameworks: Children Act, Care Act, MHA",
                    "Apply for Social Work England Approved Mental Health Professional (AMHP) training",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise or move into leadership",
                "steps": [
                    "Senior social worker → Team Manager → Service Manager",
                    "Specialise: AMHP, BIA (Best Interests Assessor), or Independent Reviewing Officer",
                    "Practice Education (supervising student placements)",
                    "Leadership programmes: NAAS (National Assessment and Accreditation System)",
                    "Principal Social Worker or Director of Adult/Children's Services pathway",
                ],
            },
        ],
        "certifications": [
            {"name": "Social Work England Registration", "provider": "Social Work England", "level": "Professional", "free": False},
            {"name": "AMHP (Approved Mental Health Professional)", "provider": "Local Authority / HEI", "level": "Professional", "free": False},
            {"name": "Best Interests Assessor (BIA / DOLS)", "provider": "HEI", "level": "Professional", "free": False},
            {"name": "Mental Health First Aid (MHFA)", "provider": "MHFA England", "level": "Beginner", "free": False},
        ],
    },

    "psychologist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study psychology and build research skills",
                "steps": [
                    "BPS-accredited BSc Psychology (first-class or 2:1 for graduate training)",
                    "Develop research methods skills: statistics, experimental design, SPSS/R",
                    "Volunteer with mental health charities (Mind, Samaritans, CAMHS)",
                    "Work as an assistant psychologist or psychological wellbeing practitioner",
                    "Build a varied work experience portfolio across clinical settings",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Train as a qualified psychologist",
                "steps": [
                    "Secure a place on a HCPC-accredited Doctorate in Clinical Psychology (DClinPsy)",
                    "Or: MSc + further training for educational, forensic, or counselling psychology",
                    "Complete placements across NHS settings: CAMHS, adult mental health, neuropsych",
                    "Conduct a doctoral research thesis",
                    "Register with HCPC as a Practitioner Psychologist",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and lead services",
                "steps": [
                    "Chartered Psychologist (CPsychol) through the BPS",
                    "Specialise in trauma, neuropsychology, health psychology, or OD",
                    "Lead psychology services or research programmes",
                    "Private practice: therapy, assessment, expert witness work",
                    "Academic career: lecture, supervise, and publish research",
                ],
            },
        ],
        "certifications": [
            {"name": "HCPC Practitioner Psychologist Registration", "provider": "Health and Care Professions Council", "level": "Professional", "free": False},
            {"name": "BPS Chartered Psychologist (CPsychol)", "provider": "British Psychological Society", "level": "Expert", "free": False},
            {"name": "DClinPsy (Doctorate in Clinical Psychology)", "provider": "NHS / HEI", "level": "Expert", "free": False},
            {"name": "BABCP CBT Accreditation", "provider": "British Association for Behavioural and Cognitive Psychotherapies", "level": "Professional", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # TRADES & SKILLED LABOUR
    # ─────────────────────────────────────────────────────────

    "electrician-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Complete an electrical apprenticeship",
                "steps": [
                    "Apply for a 4-year JIB-approved electrician apprenticeship",
                    "Study electrical theory: circuits, Ohm's law, AC/DC principles",
                    "Learn the IET Wiring Regulations (BS 7671)",
                    "Develop safe working practices and PAT testing",
                    "Achieve Level 2 NVQ/SVQ in Electrotechnical Technology",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Qualify and work independently",
                "steps": [
                    "Complete Level 3 NVQ Diploma in Installing Electrotechnical Systems",
                    "Pass the AM2 end-point assessment to become a qualified electrician",
                    "Achieve JIB Gold Card / ECS card",
                    "Work on domestic, commercial, and industrial installations",
                    "Build experience in specialist areas: solar PV, EVCPs, or commercial fit-out",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise, inspect, or run your own business",
                "steps": [
                    "Electrical Inspector & Tester (City & Guilds 2391)",
                    "18th Edition Wiring Regulations (BS 7671) qualification",
                    "Part P registered competent person for domestic work",
                    "Solar PV/battery storage installation and EV charge point qualifications",
                    "Start your own electrical contracting business",
                ],
            },
        ],
        "certifications": [
            {"name": "Level 3 NVQ Diploma – Electrotechnical Technology", "provider": "City & Guilds / EAL", "level": "Professional", "free": False},
            {"name": "18th Edition Wiring Regulations (BS 7671)", "provider": "City & Guilds 2382", "level": "Associate", "free": False},
            {"name": "Inspection & Testing (City & Guilds 2391)", "provider": "City & Guilds", "level": "Professional", "free": False},
            {"name": "ECS Gold Card (JIB-approved)", "provider": "JIB", "level": "Professional", "free": False},
        ],
    },

    "plumber-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Train as a plumber",
                "steps": [
                    "Apply for a 4-year plumbing and heating apprenticeship",
                    "Study water systems, pipework, heating, and drainage",
                    "Level 2 Diploma in Plumbing and Heating",
                    "Learn safe working practices, water regulations, and building regs",
                    "Develop hand tool skills, soldering, and jointing techniques",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Qualify and build client base",
                "steps": [
                    "Level 3 NVQ Diploma in Plumbing and Heating",
                    "Register with APHC, CIPHE, or WaterSafe as a competent person",
                    "Work on new-build, commercial, and domestic projects",
                    "Build a reputation with tradespeople and estate agents",
                    "Develop gas skills: ACS gas qualification for central heating",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and grow",
                "steps": [
                    "ACS Gas Safe registration (CCN1, CEN1) for gas work",
                    "Unvented hot water storage (G3) qualification",
                    "Oil-fired and renewable heating (heat pumps, solar thermal)",
                    "Start your own plumbing and heating business",
                    "Train as a plumbing and heating engineer for commercial contracts",
                ],
            },
        ],
        "certifications": [
            {"name": "Level 3 NVQ Diploma in Plumbing & Heating", "provider": "City & Guilds / EAL", "level": "Professional", "free": False},
            {"name": "ACS Gas Safe Registration", "provider": "IGEM / Gas Safe Register", "level": "Professional", "free": False},
            {"name": "Unvented Hot Water (G3)", "provider": "City & Guilds / APHC", "level": "Associate", "free": False},
            {"name": "Heat Pump Installer (MCS)", "provider": "MCS-approved training body", "level": "Associate", "free": False},
        ],
    },

    "carpenter-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn carpentry craft and theory",
                "steps": [
                    "Carpentry and Joinery apprenticeship (3 years)",
                    "Level 2 Diploma in Site Carpentry",
                    "Study technical drawing, material knowledge, and building regulations",
                    "Learn hand and power tool operation and safety",
                    "Develop skills in first and second fix carpentry",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on real construction projects",
                "steps": [
                    "Level 3 NVQ in Wood Occupations (Site Carpentry) or Bench Joinery",
                    "Work on new-build, fit-out, and renovation projects",
                    "CSCS Gold Card qualification",
                    "Develop specialist joinery skills: staircases, bespoke furniture, heritage restoration",
                    "Obtain a PASMA or IPAF licence for working at height",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise or run your own business",
                "steps": [
                    "Specialise in heritage joinery, bespoke furniture making, or timber framing",
                    "Construction site manager or contracts manager pathway",
                    "Set up your own carpentry and joinery business",
                    "Train as a trades teacher at a further education college",
                    "Earn City & Guilds Medal of Excellence or industry awards",
                ],
            },
        ],
        "certifications": [
            {"name": "Level 3 NVQ Wood Occupations – Site Carpentry", "provider": "City & Guilds / EAL", "level": "Professional", "free": False},
            {"name": "CSCS Gold Card", "provider": "Construction Skills Certification Scheme", "level": "Professional", "free": False},
            {"name": "PASMA Towers for Users", "provider": "PASMA", "level": "Beginner", "free": False},
            {"name": "SSSTS (Site Supervisor Safety Training Scheme)", "provider": "CITB", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # HOSPITALITY & SERVICE
    # ─────────────────────────────────────────────────────────

    "chef-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn culinary fundamentals",
                "steps": [
                    "Level 2 Award in Food Safety in Catering",
                    "NVQ Level 2 Professional Cookery or culinary school training",
                    "Master classical French techniques: knife skills, stocks, sauces, pastry",
                    "Work in a professional kitchen as a commis chef",
                    "Develop speed, organisation, and mise en place discipline",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Develop in professional kitchens",
                "steps": [
                    "Progress from commis → chef de partie → sous chef",
                    "Work in different kitchen styles: hotels, restaurants, event catering, private",
                    "Build knowledge of diverse cuisines, dietary requirements, and allergen management",
                    "Stage (work experience) in Michelin-starred or high-profile kitchens",
                    "Develop your own dishes and culinary identity",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead a kitchen",
                "steps": [
                    "Head Chef or Executive Chef role",
                    "Manage kitchen costs: GP%, waste management, menu pricing",
                    "Build and train a brigade of chefs",
                    "Open your own restaurant or food concept",
                    "Pursue Michelin recognition or win culinary competitions (Young National Chef of the Year)",
                ],
            },
        ],
        "certifications": [
            {"name": "Level 3 Award in Food Safety (RSPH / City & Guilds)", "provider": "Royal Society for Public Health", "level": "Associate", "free": False},
            {"name": "WSET Level 2 Award in Wines", "provider": "Wine & Spirit Education Trust", "level": "Beginner", "free": False},
            {"name": "Allergen Awareness Certificate", "provider": "RSPH / Highfield", "level": "Beginner", "free": False},
            {"name": "National Chef of the Year (competition)", "provider": "Craft Guild of Chefs", "level": "Expert", "free": False},
        ],
    },

    "hotel-manager-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Develop hospitality knowledge",
                "steps": [
                    "Hospitality management, business, or tourism degree",
                    "Gain front-line experience: reception, F&B service, or housekeeping",
                    "Learn hotel management systems (Opera PMS, RMS)",
                    "Understand revenue management, OTAs, and distribution channels",
                    "Develop customer service and conflict resolution skills",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Manage departments and teams",
                "steps": [
                    "Department manager roles: Front Office Manager, F&B Manager",
                    "Management trainee or graduate scheme with a hotel group (IHG, Marriott, Hilton)",
                    "Learn hotel P&L management, forecasting, and cost control",
                    "Develop HR skills: hiring, training, managing rotas, and performance reviews",
                    "Understand conference and events (C&E) management",
                ],
            },
            {
                "phase": "Advancing",
                "title": "General Manager and beyond",
                "steps": [
                    "Deputy General Manager → General Manager pathway",
                    "Develop asset management and ownership relationship skills",
                    "Open new hotel properties or lead refurbishment projects",
                    "Regional Director of Operations across multiple properties",
                    "Build a personal brand in the hospitality industry",
                ],
            },
        ],
        "certifications": [
            {"name": "CIHM (Certified in Hotel Industry Analytics)", "provider": "American Hotel & Lodging Educational Institute", "level": "Associate", "free": False},
            {"name": "Revenue Management Certification", "provider": "HSMAI", "level": "Associate", "free": False},
            {"name": "Level 3 Award in Leadership & Management (ILM)", "provider": "ILM", "level": "Associate", "free": False},
            {"name": "Food Safety & Hygiene Level 3 Supervisor", "provider": "RSPH / Highfield", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # ADMINISTRATION & OPERATIONS
    # ─────────────────────────────────────────────────────────

    "exec-assistant-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build core administrative skills",
                "steps": [
                    "Develop advanced Microsoft Office skills: Outlook, Word, Excel, PowerPoint",
                    "Learn calendar and inbox management techniques for senior executives",
                    "Study business writing: professional emails, meeting minutes, reports",
                    "Understand corporate communication and confidentiality standards",
                    "Complete a business administration or office management qualification (Level 3)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Support senior leadership",
                "steps": [
                    "Administrator or PA role to build experience supporting management",
                    "Manage complex travel arrangements, expenses, and logistics",
                    "Coordinate cross-functional projects and stakeholder meetings",
                    "Learn project management tools: Asana, Monday.com, Trello",
                    "Develop discretion and judgement in handling sensitive information",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Become a strategic partner",
                "steps": [
                    "Executive Assistant to C-suite (CEO, CFO, COO) at a large organisation",
                    "Chief of Staff pathway for those wanting broader strategic responsibility",
                    "Develop expertise in board governance, investor relations support",
                    "Manage and mentor a team of PAs or administrators",
                    "PACE or IAM Chartered PA qualification for professional recognition",
                ],
            },
        ],
        "certifications": [
            {"name": "ILM Level 3 Certificate in Leadership & Management", "provider": "ILM", "level": "Associate", "free": False},
            {"name": "Microsoft Office Specialist (MOS) Master", "provider": "Microsoft", "level": "Professional", "free": False},
            {"name": "Certified Administrative Professional (CAP)", "provider": "PACE", "level": "Professional", "free": False},
            {"name": "Project Management Fundamentals (APM)", "provider": "APM", "level": "Beginner", "free": False},
            {"name": "PRINCE2 Foundation", "provider": "Axelos / PeopleCert", "level": "Associate", "free": False},
        ],
    },

    "proj-mgr-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn project management methodology",
                "steps": [
                    "Understand the project lifecycle: initiation, planning, execution, closure",
                    "Study PRINCE2 or PMI/PMBOK frameworks",
                    "Learn Agile and Scrum ceremonies: sprints, stand-ups, retrospectives",
                    "Develop scheduling skills with MS Project, Smartsheet, or Jira",
                    "Complete APM Project Fundamentals Qualification (PFQ)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Deliver real projects",
                "steps": [
                    "Junior project coordinator or project support officer role",
                    "Manage small projects end-to-end with a defined budget and timeline",
                    "Develop risk registers, RAID logs, and project status reports",
                    "Manage stakeholder communications and change requests",
                    "Achieve PRINCE2 Practitioner or PMP certification",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead complex programmes",
                "steps": [
                    "Senior Project Manager → Programme Manager → Portfolio Manager",
                    "Manage interdependent projects with large budgets (£1M+)",
                    "Develop business case writing and benefits realisation skills",
                    "MSP (Managing Successful Programmes) or P3O qualification",
                    "Director of Project Management Office (PMO) career path",
                ],
            },
        ],
        "certifications": [
            {"name": "PRINCE2 Foundation & Practitioner", "provider": "Axelos / PeopleCert", "level": "Professional", "free": False},
            {"name": "PMP (Project Management Professional)", "provider": "PMI", "level": "Professional", "free": False},
            {"name": "APM Project Management Qualification (PMQ)", "provider": "APM", "level": "Associate", "free": False},
            {"name": "Certified Scrum Master (CSM)", "provider": "Scrum Alliance", "level": "Associate", "free": False},
            {"name": "MSP (Managing Successful Programmes)", "provider": "Axelos / PeopleCert", "level": "Expert", "free": False},
        ],
    },

    "business-analyst-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn BA tools and techniques",
                "steps": [
                    "Business, IT, or management undergraduate degree",
                    "Study requirements elicitation: interviews, workshops, use cases, user stories",
                    "Learn process mapping tools: BPMN, swimlane diagrams, value stream maps",
                    "Develop SQL skills for data querying and analysis",
                    "Complete BCS Foundation Certificate in Business Analysis",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work on business change projects",
                "steps": [
                    "Junior BA or business analyst placement within an IT or change team",
                    "Document as-is and to-be processes, produce business requirements documents",
                    "Run stakeholder workshops and manage sign-off processes",
                    "Work in Agile teams writing epics, stories, and acceptance criteria",
                    "Develop skills in data visualisation (Power BI, Tableau)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead strategic analysis",
                "steps": [
                    "Senior BA → Lead BA → BA Manager or Product Owner",
                    "Develop enterprise architecture and business capability modelling skills",
                    "BCS International Diploma in Business Analysis",
                    "Specialise: data analytics, ERP implementations (SAP, Salesforce), or digital transformation",
                    "Transition into solution architecture or product management",
                ],
            },
        ],
        "certifications": [
            {"name": "BCS Foundation Certificate in Business Analysis", "provider": "BCS", "level": "Beginner", "free": False},
            {"name": "BCS International Diploma in Business Analysis", "provider": "BCS", "level": "Professional", "free": False},
            {"name": "CBAP (Certified Business Analysis Professional)", "provider": "IIBA", "level": "Expert", "free": False},
            {"name": "Salesforce Certified Business Analyst", "provider": "Salesforce", "level": "Associate", "free": False},
            {"name": "Microsoft Power BI Data Analyst (PL-300)", "provider": "Microsoft", "level": "Associate", "free": False},
        ],
    },

    "operations-mgr-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Understand business operations",
                "steps": [
                    "Business management, operations, or engineering undergraduate degree",
                    "Learn process improvement methodologies: Lean, Six Sigma, Kaizen",
                    "Develop data analysis and reporting skills (Excel, Power BI)",
                    "Study supply chain, procurement, and inventory management basics",
                    "Gain frontline operational experience in your target industry",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Lead operational teams",
                "steps": [
                    "Operations coordinator or team leader role",
                    "Manage KPIs, SLAs, and operational dashboards",
                    "Lead process improvement initiatives with measurable outcomes",
                    "Develop budget management and cost control skills",
                    "Complete Lean or Six Sigma Green Belt certification",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Drive strategic operations",
                "steps": [
                    "Operations Manager → Head of Operations → COO career path",
                    "Lead organisation-wide transformation and change programmes",
                    "Develop P&L accountability and business case skills",
                    "Six Sigma Black Belt for advanced process improvement leadership",
                    "MBA to complement operational expertise with strategic business acumen",
                ],
            },
        ],
        "certifications": [
            {"name": "Lean Six Sigma Green Belt", "provider": "ASQ / IASSC", "level": "Associate", "free": False},
            {"name": "Lean Six Sigma Black Belt", "provider": "ASQ / IASSC", "level": "Professional", "free": False},
            {"name": "APICS CSCP (Certified Supply Chain Professional)", "provider": "APICS", "level": "Professional", "free": False},
            {"name": "CMI Level 5 Management & Leadership", "provider": "CMI", "level": "Associate", "free": False},
            {"name": "MBA (Master of Business Administration)", "provider": "University", "level": "Expert", "free": False},
        ],
    },

    "supply-chain-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Learn supply chain fundamentals",
                "steps": [
                    "Supply chain management, logistics, or business degree",
                    "Understand the end-to-end supply chain: procurement, production, distribution",
                    "Learn ERP and supply chain systems (SAP, Oracle, Dynamics)",
                    "Study demand forecasting, inventory optimisation, and warehousing",
                    "Develop data analysis skills for supply chain metrics",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Manage procurement and logistics",
                "steps": [
                    "Supply chain analyst, procurement coordinator, or logistics role",
                    "Manage supplier relationships and negotiate contracts",
                    "Implement inventory control systems and KPI reporting",
                    "Work with 3PL (third-party logistics) providers",
                    "CIPS Level 4 Award in Procurement and Supply",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead global supply chain strategy",
                "steps": [
                    "Supply Chain Manager → Head of Procurement → VP Supply Chain",
                    "Design resilient multi-tier supplier strategies",
                    "Lead supply chain digitalisation and sustainability programmes",
                    "CIPS Level 6 Professional Diploma (MCIPS Chartered status)",
                    "Develop expertise in sustainable and ethical supply chains",
                ],
            },
        ],
        "certifications": [
            {"name": "CIPS Level 4 Award in Procurement and Supply", "provider": "CIPS", "level": "Associate", "free": False},
            {"name": "MCIPS (Chartered Institute of Procurement & Supply)", "provider": "CIPS", "level": "Expert", "free": False},
            {"name": "APICS CSCP (Certified Supply Chain Professional)", "provider": "APICS", "level": "Professional", "free": False},
            {"name": "Lean Six Sigma Green Belt", "provider": "ASQ / IASSC", "level": "Associate", "free": False},
            {"name": "SAP Certified Application Associate – MM", "provider": "SAP", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # FINANCE (additional)
    # ─────────────────────────────────────────────────────────

    "actuary-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Build mathematical and statistical foundations",
                "steps": [
                    "Mathematics, statistics, actuarial science, or economics degree (2:1 minimum)",
                    "Study probability, financial mathematics, and statistical modelling",
                    "Learn Excel, R, and/or Python for actuarial data analysis",
                    "Begin the IFoA (Institute and Faculty of Actuaries) examination pathway",
                    "Apply for actuarial graduate schemes at insurers, consultancies, or the public sector",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Progress through professional exams",
                "steps": [
                    "Actuarial analyst role with exam support from your employer",
                    "Pass CS1, CS2, CM1, CM2 (Core Principles) IFoA exams",
                    "Develop experience in your chosen practice area: life insurance, general insurance, pensions, or investments",
                    "Pass CB1, CB2, CB3 (Core Business) and CP exams",
                    "Gain 3 years of relevant work experience for Fellowship",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Qualify and lead",
                "steps": [
                    "Pass SP/SA (Specialist Principles/Applications) exams to qualify as a Fellow (FIA)",
                    "Appointed Actuary or Chief Actuary career path",
                    "Develop leadership and business communication skills",
                    "Specialise in capital modelling, pricing, reserving, or risk management",
                    "Contribute to IFoA research papers and working parties",
                ],
            },
        ],
        "certifications": [
            {"name": "FIA (Fellow of the Institute and Faculty of Actuaries)", "provider": "IFoA", "level": "Expert", "free": False},
            {"name": "IFoA Certified Actuarial Analyst (CAA)", "provider": "IFoA", "level": "Associate", "free": False},
            {"name": "CFA Level 1", "provider": "CFA Institute", "level": "Associate", "free": False},
            {"name": "CERA (Chartered Enterprise Risk Actuary)", "provider": "IFoA", "level": "Expert", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # HEALTHCARE (additional)
    # ─────────────────────────────────────────────────────────

    "dentist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Complete dental training",
                "steps": [
                    "5-year BDS (Bachelor of Dental Surgery) from a GDC-accredited university",
                    "Develop core clinical skills: examinations, fillings, extractions, radiography",
                    "Complete clinical placements in hospital, community, and general dental practice",
                    "Pass MJDF or MFDS Royal College membership examinations",
                    "Register with the GDC (General Dental Council)",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Foundation training and associate dentistry",
                "steps": [
                    "Complete 1-year Dental Foundation Training (DFT) in an approved practice",
                    "Work as an associate dentist in NHS and/or private practice",
                    "Develop a full range of restorative skills: crowns, bridges, dentures",
                    "Build a patient base and develop your clinical reputation",
                    "Pursue CPD in areas of interest: implants, orthodontics, endodontics",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise or become a principal",
                "steps": [
                    "Apply for specialist training in orthodontics, oral surgery, periodontics, or endodontics",
                    "Or become a practice principal / dental practice owner",
                    "Develop implantology skills (ITI or Straumann training programmes)",
                    "Pursue a DClinDent or MClinDent for specialist recognition",
                    "Academic dentistry: research, teaching, and clinical trials",
                ],
            },
        ],
        "certifications": [
            {"name": "GDC Registration (UK)", "provider": "General Dental Council", "level": "Professional", "free": False},
            {"name": "MJDF (Membership of the Joint Dental Faculties)", "provider": "RCS England", "level": "Professional", "free": False},
            {"name": "MFDS (Membership of the Faculty of Dental Surgery)", "provider": "Royal College of Surgeons", "level": "Professional", "free": False},
            {"name": "ITI Implantology Diploma", "provider": "International Team for Implantology", "level": "Professional", "free": False},
        ],
    },

    "occupational-therapist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as an occupational therapist",
                "steps": [
                    "HCPC-approved BSc or MSc Occupational Therapy (3–4 years)",
                    "Study occupational science, anatomy, psychology, and therapeutic models",
                    "Complete practice placements in physical and mental health settings",
                    "Register with HCPC as a Practitioner (Occupational Therapist)",
                    "RCOT (Royal College of OT) membership for CPD and professional community",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Develop specialist clinical skills",
                "steps": [
                    "Band 5 OT role in NHS, social care, or independent sector",
                    "Complete preceptorship and develop skills in your chosen specialty",
                    "Specialise: hand therapy, neurorehabilitation, mental health, paediatrics, or vocational rehabilitation",
                    "Complete postgraduate training in specialist assessment tools",
                    "Aim for Band 6 Senior OT within 2–3 years",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Advanced practice or leadership",
                "steps": [
                    "Advanced OT Practitioner or Consultant OT pathway",
                    "MSc in Advanced OT Practice or specialist area",
                    "Leadership roles: OT Team Manager, Head of OT Services",
                    "Independent practice: medico-legal assessments, private rehabilitation",
                    "Contribute to RCOT research and clinical guidelines development",
                ],
            },
        ],
        "certifications": [
            {"name": "HCPC Registration (UK)", "provider": "Health and Care Professions Council", "level": "Professional", "free": False},
            {"name": "RCOT Specialist Section Membership", "provider": "Royal College of Occupational Therapists", "level": "Associate", "free": False},
            {"name": "Sensory Integration Certification (CLASI)", "provider": "CLASI", "level": "Professional", "free": False},
            {"name": "Mental Health First Aid (MHFA)", "provider": "MHFA England", "level": "Beginner", "free": False},
        ],
    },

    "personal-trainer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Qualify as a personal trainer",
                "steps": [
                    "Level 2 Certificate in Gym Instructing (prerequisite for PT qualification)",
                    "Level 3 Diploma in Personal Training (CIMSPA-endorsed or REPs-recognised)",
                    "Study anatomy, exercise physiology, nutrition basics, and client assessment",
                    "Develop communication, motivation, and behaviour change skills",
                    "Obtain first aid certification and public liability insurance",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build a client base",
                "steps": [
                    "Work in a gym as an employed or self-employed PT",
                    "Develop a niche: weight loss, strength & conditioning, pre/postnatal, older adults",
                    "Build an online presence: Instagram, YouTube, or a fitness app",
                    "Deliver group fitness classes alongside 1-to-1 training",
                    "Develop nutrition knowledge (Level 4 Sports Nutrition)",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Specialise and scale",
                "steps": [
                    "Level 4 specialist qualifications: obesity and diabetes, exercise referral, sports conditioning",
                    "Build an online coaching business with app-based programme delivery",
                    "Open your own private studio or gym",
                    "Coach elite athletes or partner with sports clubs",
                    "Develop additional income: online courses, retreats, supplement collaborations",
                ],
            },
        ],
        "certifications": [
            {"name": "Level 3 Diploma in Personal Training", "provider": "Active IQ / NASM / CIMSPA", "level": "Associate", "free": False},
            {"name": "NASM Certified Personal Trainer (CPT)", "provider": "NASM", "level": "Associate", "free": False},
            {"name": "Level 4 Certificate in Sports Nutrition", "provider": "CISSN / ISSN", "level": "Professional", "free": False},
            {"name": "CrossFit Level 1 Trainer Certificate", "provider": "CrossFit", "level": "Beginner", "free": False},
            {"name": "First Aid at Work (3-day)", "provider": "HSE-approved provider", "level": "Beginner", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # DESIGN & ARCHITECTURE
    # ─────────────────────────────────────────────────────────

    "architect-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Complete architectural education",
                "steps": [
                    "ARB/RIBA-validated BA(Hons) Architecture (3 years) — Part 1",
                    "Develop skills in design, technical drawing, and model making",
                    "Learn AutoCAD, Revit, SketchUp, and Adobe Creative Suite",
                    "Study architectural history, construction technology, and structural principles",
                    "Year-out placement (Part 1 practical experience) in an architectural practice",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Qualify as an architect",
                "steps": [
                    "MArch (Master of Architecture) — Part 2 (2 years)",
                    "24 months of practical experience logged in PEDR (Part 3 preparation)",
                    "Pass the ARB Part 3 professional examination to register as an architect",
                    "Work across project stages: planning, technical design, contract administration",
                    "Develop expertise in planning law, building regulations, and NBS specifications",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead projects and build a practice",
                "steps": [
                    "Project architect → Associate → Director pathway",
                    "Develop RIBA Chartered Membership (RIBA) for professional recognition",
                    "Lead the design and delivery of complex commercial, residential, or civic projects",
                    "Specialise: healthcare, education, heritage, sustainability, or urban design",
                    "Set up your own architectural practice or move into masterplanning",
                ],
            },
        ],
        "certifications": [
            {"name": "ARB Registration (Architect)", "provider": "Architects Registration Board", "level": "Professional", "free": False},
            {"name": "RIBA Chartered Member (RIBA)", "provider": "Royal Institute of British Architects", "level": "Professional", "free": False},
            {"name": "BREEAM Assessor", "provider": "BRE Group", "level": "Associate", "free": False},
            {"name": "Autodesk Certified Professional: Revit", "provider": "Autodesk", "level": "Professional", "free": False},
            {"name": "LEED Accredited Professional", "provider": "US Green Building Council", "level": "Associate", "free": False},
        ],
    },

    "interior-designer-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Study interior design principles",
                "steps": [
                    "BA(Hons) Interior Design or Interior Architecture from an NKS-accredited programme",
                    "Study space planning, material specifications, lighting design, and colour theory",
                    "Learn AutoCAD, SketchUp, and 3ds Max or Lumion for visualisations",
                    "Develop hand sketching and presentation skills",
                    "Build a strong student portfolio through academic projects",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Work in a studio and build a portfolio",
                "steps": [
                    "Junior interior designer at a residential or commercial design studio",
                    "Manage client briefs, prepare mood boards, and produce specification documents",
                    "Develop contractor and supplier relationships",
                    "Learn FF&E (Furniture, Fixtures and Equipment) procurement and project coordination",
                    "Enter design competitions: BIID, Andrew Martin International Designer of the Year",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Lead projects and build a brand",
                "steps": [
                    "Senior designer → Associate → Interior Design Director",
                    "BIID (British Institute of Interior Design) Registered status",
                    "Lead large-scale commercial, hospitality, or high-end residential projects",
                    "Build your own design studio with a distinct aesthetic identity",
                    "Develop supplier partnerships and product collaborations",
                ],
            },
        ],
        "certifications": [
            {"name": "BIID Registered Interior Designer", "provider": "British Institute of Interior Design", "level": "Professional", "free": False},
            {"name": "NCIDQ Certificate (Interior Design Qualification)", "provider": "CIDQ", "level": "Professional", "free": False},
            {"name": "Autodesk AutoCAD Certified Professional", "provider": "Autodesk", "level": "Associate", "free": False},
            {"name": "WELL AP (WELL Accredited Professional)", "provider": "IWBI", "level": "Associate", "free": False},
        ],
    },

    # ─────────────────────────────────────────────────────────
    # MEDIA & COMMUNICATIONS
    # ─────────────────────────────────────────────────────────

    "journalist-1": {
        "roadmap": [
            {
                "phase": "Foundation",
                "title": "Develop journalism craft",
                "steps": [
                    "Journalism, English, media studies, or any degree with strong writing skills",
                    "Learn news writing fundamentals: inverted pyramid, accuracy, balance",
                    "Contribute to student newspapers, blogs, or hyperlocal outlets",
                    "Complete the NCTJ (National Council for the Training of Journalists) Diploma",
                    "Develop shorthand (Teeline) to 100wpm for NCTJ qualification",
                ],
            },
            {
                "phase": "Building Experience",
                "title": "Build a portfolio and enter the industry",
                "steps": [
                    "Journalism internship or local newspaper/digital outlet role",
                    "Develop a specialism: politics, tech, finance, sport, culture, or investigations",
                    "Learn multimedia production: video, audio, social media, and data journalism",
                    "Build a strong portfolio of published work across formats",
                    "Develop source networks and Freedom of Information (FoI) skills",
                ],
            },
            {
                "phase": "Advancing",
                "title": "Reach senior editorial roles",
                "steps": [
                    "Staff reporter → Senior Reporter → Deputy Editor → Editor",
                    "Specialism in long-form investigations or broadcast journalism",
                    "Develop editorial judgement and team management skills",
                    "Executive editor, editor-in-chief, or editorial director roles",
                    "Freelance journalism or media consultancy as an alternative path",
                ],
            },
        ],
        "certifications": [
            {"name": "NCTJ Diploma in Journalism", "provider": "National Council for the Training of Journalists", "level": "Professional", "free": False},
            {"name": "Google News Initiative Certification", "provider": "Google", "level": "Beginner", "free": True},
            {"name": "Data Journalism Certificate", "provider": "Knight Center for Journalism (UT Austin)", "level": "Associate", "free": True},
            {"name": "Journalism MA / PGDip", "provider": "City, Cardiff, Sheffield, or similar universities", "level": "Professional", "free": False},
        ],
    },
}
