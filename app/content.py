SITE = {
    "title": "Omer Abraham — AI & Data Solutions Engineer",
    "name": "OMER ABRAHAM",
    "hero_eyebrow": "// ai_&_data_solutions_engineer",
    "hero_sub": (
        "I design and build intelligent data systems that connect AI, automation, "
        "and analytics into end-to-end business solutions — from SQL pipelines and "
        "BI dashboards to AI agents and automated workflows."
    ),
    "query_line": [
        ("kw", "SELECT"), ("text", " focus "), ("kw", "FROM"), ("text", " career "),
        ("kw", "WHERE"), ("text", " stack = "), ("str", "'SAP + BI + AI'"),
        ("text", " "), ("kw", "AND"), ("text", " impact = "), ("str", "'measurable'"), ("text", ";"),
    ],
    "email": "omerabr93@gmail.com",
    "phone": "0508849661",
    "phone_display": "050-884-9661",
    "linkedin": "https://www.linkedin.com/in/omer-abraham-841a981a3",
    "location": "Holon, Israel",
}

SKILLS = [
    {"title": "AI & Automation", "body": "OpenAI API, AI agents, prompt engineering, Make.com, automated workflows"},
    {"title": "Data Engineering", "body": "BigQuery, ETL / ELT pipelines, data integration, incremental loads, GCP"},
    {"title": "Business Intelligence", "body": "Power BI, DAX, data modeling, KPI definition, executive dashboards"},
    {"title": "SQL", "body": "Advanced SQL, stored procedures, CTEs, window functions, query optimization"},
    {"title": "Cloud & APIs", "body": "GCP, Cloud Functions, REST APIs, OAuth 2.0, Google Ads API, Shopify API"},
    {"title": "ERP", "body": "SAP Business One, Service Layer, financial & operational reporting"},
]

EXPERIENCE = [
    {
        "date": "Jul 2023 — Present",
        "role": "BI Developer",
        "company": "Dr Pach Vetzeva",
        "bullets": [
            "Built a BI infrastructure spanning 50+ dashboards and data catalogs in SQL and Power BI",
            "Automated key processes, cutting operational costs by 20%",
            "Defined consistent KPIs across departments and mentored 30+ employees on data literacy",
            "Now extending the role into AI-driven automation: SAP B1 integration debugging and a self-service AI knowledge tool to cut support load",
        ],
    },
    {
        "date": "Jan 2023 — Jun 2024",
        "role": "Founder & Head of Data Analytics",
        "company": "DataVision · independent / freelance",
        "bullets": [
            "Built plug-and-play eCommerce dashboards covering sales, marketing, and customer analytics",
            "Designed ETL pipelines integrating WooCommerce, Facebook Ads, Google Ads, and DynamoDB into BigQuery",
            "Led and mentored a data analytics team across SQL, DAX, Python, and cloud / API integrations",
        ],
    },
    {
        "date": "Mar 2022 — Jul 2023",
        "role": "SAP Business One Implementor",
        "company": "Xioma Information Solutions",
        "bullets": [
            "Implemented SAP Business One to optimize business processes for clients",
            "Built financial, inventory, and operational reports using SQL and SAP HANA",
            "Developed custom T-SQL to streamline data processing and improve system efficiency",
        ],
    },
]

WORK = [
    {
        "tag": "integration",
        "title": "Branch-aware invoice routing",
        "lines": [
            ("problem", "Invoices were silently falling back to the wrong garage credentials whenever a branch's identifier was missing."),
            ("approach", "Traced the failure through the integration layer and rebuilt the branch-token resolution so missing identifiers are skipped, not guessed."),
            ("result", "Invoices now route to the correct branch every time, with no silent fallbacks."),
        ],
    },
    {
        "tag": "automation",
        "title": "Self-updating job cards",
        "lines": [
            ("problem", "Vehicle pickup / return fields on job cards stopped refreshing whenever upstream data was incomplete."),
            ("approach", "Rebuilt the recalculation logic in SQL to handle missing source fields gracefully instead of failing silently."),
            ("result", "Job cards stay accurate automatically, removing a recurring manual fix."),
        ],
    },
    {
        "tag": "ai tools",
        "title": "AI helpdesk for SAP users",
        "lines": [
            ("problem", "Repetitive SAP questions were consuming hours of support time every week."),
            ("approach", "Prototyped a self-service tool where staff ask plain-language questions and an LLM answers from internal documentation."),
            ("result", "A working concept aimed at meaningfully cutting support ticket volume."),
        ],
    },
]

EDUCATION = [
    {"title": "B.A. Economics and Management", "detail": "College of Management · 2019 – 2021"},
]

FOCUS_AREAS = [
    {"title": "Google Cloud — BigQuery & Data Engineering", "detail": "2023 – present"},
    {"title": "AI & Automation Engineering — OpenAI API, Make.com, agentic workflows", "detail": "2023 – present"},
]
