"""Curated CUNY student organizations used for demo seed data.

Names are sourced from the CUNY Student Organizations Directory JSON endpoint
referenced in docs/DATA_SOURCES.md. Obvious directory typos and duplicate
listings are normalized for display.
"""

from __future__ import annotations


# BMCC is listed first so its demo content keeps stable early IDs for the demo.
CUNY_CLUB_NAMES: dict[str, list[str]] = {
    "BMCC": [
        "Business and Entrepreneurship Club",
        "Economics, Equality and Environment Academic Club",
        "Anime Club",
        "Computer Programming Club",
        "Photography Club",
        "FinTech and Innovation Society",
    ],
    "BARUCH": [
        "Accounting Society",
        "Actuarial Society",
        "Alternative Investment Club",
        "American Marketing Association",
        "Archery Club",
        "Association for Information Systems",
    ],
    "BRONX": [
        "African Student Association",
        "BCC Student Government Association",
        "Hip Hop Club",
        "Muslim Student Association",
        "Phi Theta Kappa",
        "Spoken Word Club",
    ],
    "BROOKLYN": [
        "Accounting Society",
        "American Sign Language Club",
        "American Medical Students Association",
        "Anime and Manga Corps",
        "Anthropology Club",
        "Badminton Club",
    ],
    "CCNY": [
        "Association for Computing Machinery (ACM)",
        "American Institute of Architecture Students",
        "American Institute of Chemical Engineers",
        "American Society of Civil Engineers CCNY Student Chapter",
        "Arab Student Association of CCNY",
        "Association for Ethnic Minority Issues",
    ],
    "CITYTECH": [
        "American Society of Civil Engineers",
        "American Society of Mechanical Engineers",
        "Bangladesh Student Association",
        "City Tech Pride Club",
        "Data Science and Technology Innovation Club",
        "Economics Club",
    ],
    "CSI": [
        "African International Club",
        "ALPFA CSI",
        "Asian American Pacific Islander Club",
        "Black Student Union",
        "Japanese Visual Cultural Club",
        "League of Historians",
    ],
    "GUTTMAN": [
        "Abilities Club",
        "Gaming Grizzlies",
        "Guttman Media Club",
        "Muslim Student Association",
        "Phi Theta Kappa Honor Society",
        "Stonewall LGBTQ+ Club",
    ],
    "HOSTOS": [
        "Animation Club",
        "Caiman Swim Club",
        "English Club",
        "Hostos Environmental Club",
        "The Rainbow Club",
        "The Scholarship Club at Hostos",
    ],
    "HUNTER": [
        "Accounting Society",
        "Asian Student Union",
        "Association of Business Students",
        "Black Student Union",
        "Dance Now",
        "Girls Who Code",
    ],
    "JOHNJAY": [
        "African Student Association",
        "Artist United",
        "Computer Science Society",
        "Criminology Club",
        "Forensic Science Society",
        "International Criminal Justice",
    ],
    "KINGSBOROUGH": [
        "Art Club",
        "Art History Club",
        "International Student Union",
        "Kingsborough Theater Club",
        "Photo Club",
        "Recreation Club",
    ],
    "LAGUARDIA": [
        "Entrepreneur Club",
        "Film Club",
        "International Students Club",
        "Nutrition & Culinary Management Club",
        "STEM Club",
        "Theatre Club",
    ],
    "LEHMAN": [
        "African Students Association",
        "Afrobeats Dance Club",
        "Anime & Storytelling Club",
        "Dance Ensemble",
        "Film & Theatre Club",
        "Hana Maru Club",
    ],
    "MACAULAY": [
        "Book Club",
        "Chamber Music Society",
        "Chess Club",
        "Comedy Collective",
        "D&D Guild",
        "Macaulay Business Club",
    ],
    "MEDGAR": [
        "Association for Computing Machinery (ACM)",
        "Caribbean Village",
        "Creative Soul Art Club",
        "Entrepreneurship & Technology Club",
        "Haitian American Student Association",
        "MEC Allstars Dance Team",
    ],
    "QUEENS": [
        "Anime Club",
        "Arabian Club",
        "Ascend Queens College Chapter",
        "Business and Liberal Arts Student Association",
        "Caribbean Student Association",
        "Ceramics Club",
    ],
    "QUEENSBOROUGH": [
        "Art and Design Development Club",
        "Bangladesh Student Association",
        "Chemistry Club",
        "Creative Writing Club",
        "Criminal Justice Club",
        "Health Sciences Student Club",
    ],
    "YORK": [
        "CUNY Coalition for Students with Disabilities at York College",
        "Muslim Student Organization",
        "National Association of Black Accountants",
        "York College Music Club",
        "York College Nursing Club",
        "York Student Occupational Therapy Association",
    ],
}


# Explicit category overrides where the name alone is ambiguous.
CATEGORY_OVERRIDES = {
    ("BMCC", "Economics, Equality and Environment Academic Club"): "Business",
    ("BMCC", "Anime Club"): "Gaming",
    ("BMCC", "Business and Entrepreneurship Club"): "Business",
    ("BMCC", "Computer Programming Club"): "Technology",
    ("BMCC", "Photography Club"): "Arts",
    ("BMCC", "FinTech and Innovation Society"): "Business",
    ("MACAULAY", "Chess Club"): "Gaming",
    ("MACAULAY", "D&D Guild"): "Gaming",
    ("MACAULAY", "Chamber Music Society"): "Arts",
    ("BRONX", "Phi Theta Kappa"): "Other",
}

CATEGORY_RULES = [
    (
        "Health",
        (
            "nurs",
            "medical",
            "medicine",
            "health",
            "wellness",
            "nutrition",
            "therapy",
            "public health",
        ),
    ),
    (
        "Sports",
        ("archery", "badminton", "swim", "sport", "athletic", "recreation", "dance", "dancers"),
    ),
    (
        "Gaming",
        ("anime", "gaming", "grizzlies", "comics", "d&d", "game", "esports"),
    ),
    (
        "Technology",
        (
            "computer",
            "computing",
            "data",
            "stem",
            "engineer",
            "robotics",
            "cyber",
            "information systems",
            "fintech",
            "architecture",
            "chemistry",
            "physics",
            "math",
        ),
    ),
    (
        "Business",
        (
            "account",
            "actuar",
            "investment",
            "marketing",
            "business",
            "entrepreneur",
            "economics",
            "finance",
            "ascend",
            "alpfa",
            "capital",
            "management",
            "occupational therapy",
        ),
    ),
    (
        "Arts",
        (
            "art",
            "photo",
            "film",
            "theater",
            "theatre",
            "music",
            "dance",
            "creative",
            "writing",
            "book",
            "comedy",
            "ceramic",
            "design",
            "animation",
            "media",
            "poetry",
            "fashion",
        ),
    ),
    (
        "Service",
        (
            "environment",
            "green",
            "homeless",
            "disabilit",
            "service",
            "volunteer",
            "impact",
            "rainbow",
            "stonewall",
            "pride",
            "abilities",
            "scholarship",
            "government",
            "student government",
        ),
    ),
    (
        "Culture",
        (
            "african",
            "asian",
            "arab",
            "armenian",
            "bangladesh",
            "caribbean",
            "chinese",
            "cultural",
            "dominic",
            "haitian",
            "international",
            "jewish",
            "latin",
            "muslim",
            "nepali",
            "pacific",
            "student union",
            "black student",
            "queer",
            "lgbt",
            "deewane",
            "hana maru",
            "ritmos",
            "acentos",
            "american sign language",
            "language",
            "history",
            "criminal justice",
            "criminology",
            "forensic",
            "debate",
        ),
    ),
    (
        "Other",
        ("honor", "leadership", "society", "phi theta", "national association", "national society"),
    ),
]


def infer_category(campus: str, name: str) -> str:
    override = CATEGORY_OVERRIDES.get((campus, name))
    if override:
        return override
    lowered = name.lower()
    for category, keywords in CATEGORY_RULES:
        if any(keyword in lowered for keyword in keywords):
            return category
    return "Other"
