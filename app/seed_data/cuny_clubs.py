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


# Illustrative marks cropped from competition reference sheets.
# Club names were checked against the CUNY Student Organizations Directory
# JSON on 2026-12-05. The artwork itself is not an official campus or club logo.
# Official directory profile photos were not copied: the CUNY media-library page
# is a staff CMS guide and does not grant a public reuse license.
DIRECTORY_RETRIEVED = "2026-12-05"
DIRECTORY_URL = (
    "https://www.cuny.edu/about/administration/offices/student-affairs/"
    "programs-services/student-life/student-organizations-directory/"
)
LOGO_ATTRIBUTION = (
    "Illustrative demo asset supplied for CUNY ClubHub. "
    "Not an official club, campus, or CUNY logo."
)

# Sheet labels that are not represented as active clubs.
EXCLUDED_SHEET_LABELS = (
    {
        "label": "SMITH (Student Investment Fund)",
        "reason": "Not listed in the CUNY Student Organizations Directory retrieved 2026-12-05. The reference sheet also repeated this artwork.",
    },
    {
        "label": "Baruch Crypto Club",
        "reason": "Not listed in the CUNY Student Organizations Directory retrieved 2026-12-05.",
    },
)

# (campus code, display name) -> local asset and directory listing.
ILLUSTRATIVE_LOGOS: dict[tuple[str, str], dict[str, str]] = {
    ("CCNY", "American Institute of Architecture Students"): {
        "file": "images/logos/ccny-aias.webp",
        "directory_name": "American Institute of Architecture Students (AIAS)",
        "directory_college": "CCNY",
    },
    ("CCNY", "American Society of Civil Engineers CCNY Student Chapter"): {
        "file": "images/logos/ccny-asce.webp",
        "directory_name": "American Society of Civil Engineers CCNY Student Chapter (ASCE)",
        "directory_college": "CCNY",
    },
    ("CCNY", "Arab Student Association of CCNY"): {
        "file": "images/logos/ccny-asa.webp",
        "directory_name": "Arab Student Association of CCNY (ASA)",
        "directory_college": "CCNY",
    },
    ("CCNY", "American Institute of Chemical Engineers"): {
        "file": "images/logos/ccny-aiche.webp",
        "directory_name": "American Institute of Chemical Engineers",
        "directory_college": "CCNY",
    },
    ("CCNY", "Association for Computing Machinery (ACM)"): {
        "file": "images/logos/ccny-acm.webp",
        "directory_name": "ACM Association for Computing Machinery",
        "directory_college": "CCNY",
    },
    ("CCNY", "Association for Ethnic Minority Issues"): {
        "file": "images/logos/ccny-aemi.webp",
        "directory_name": "Association for Ethnic Minority Issues (AEMI)",
        "directory_college": "CCNY",
    },
    ("BRONX", "BCC Student Government Association"): {
        "file": "images/logos/bronx-sga.webp",
        "directory_name": "BCC Student Government Association",
        "directory_college": "Bronx Community College",
    },
    ("BRONX", "Muslim Student Association"): {
        "file": "images/logos/bronx-msa.webp",
        "directory_name": "Muslim Student Association",
        "directory_college": "Bronx Community College",
    },
    ("BRONX", "African Student Association"): {
        "file": "images/logos/bronx-asa.webp",
        "directory_name": "African Student Association",
        "directory_college": "Bronx Community College",
    },
    ("BRONX", "Hip Hop Club"): {
        "file": "images/logos/bronx-hiphop.webp",
        "directory_name": "Hip Hop Club",
        "directory_college": "Bronx Community College",
    },
    ("BRONX", "Phi Theta Kappa"): {
        "file": "images/logos/bronx-ptk.webp",
        "directory_name": "Phi Theta Kappa",
        "directory_college": "Bronx Community College",
    },
    ("BRONX", "Spoken Word Club"): {
        "file": "images/logos/bronx-spoken.webp",
        "directory_name": "Spoken Word Club",
        "directory_college": "Bronx Community College",
    },
    ("BMCC", "Photography Club"): {
        "file": "images/logos/bmcc-photo.webp",
        "directory_name": "Photography Club",
        "directory_college": "BMCC",
    },
    ("BMCC", "Anime Club"): {
        "file": "images/logos/bmcc-anime.webp",
        "directory_name": "Anime Club",
        "directory_college": "BMCC",
    },
    ("BMCC", "Business and Entrepreneurship Club"): {
        "file": "images/logos/bmcc-business.webp",
        "directory_name": "Business & Entrepreneur Club",
        "directory_college": "BMCC",
    },
    ("BMCC", "FinTech and Innovation Society"): {
        "file": "images/logos/bmcc-fintech.webp",
        "directory_name": "FinTech and Innovation Society",
        "directory_college": "BMCC",
    },
    ("BMCC", "Computer Programming Club"): {
        "file": "images/logos/bmcc-programming.webp",
        "directory_name": "Comuter Programming Club",
        "directory_college": "BMCC",
    },
    ("BMCC", "Economics, Equality and Environment Academic Club"): {
        "file": "images/logos/bmcc-eee.webp",
        "directory_name": "Economics, Equality and Environment Academic Club",
        "directory_college": "BMCC",
    },
    ("CITYTECH", "City Tech Pride Club"): {
        "file": "images/logos/citytech-pride.webp",
        "directory_name": "City Tech Pride Club",
        "directory_college": "City Tech",
    },
    ("CITYTECH", "American Society of Mechanical Engineers"): {
        "file": "images/logos/citytech-asme.webp",
        "directory_name": "American Society of Mechanical Engineers (ASME)",
        "directory_college": "City Tech",
    },
    ("CITYTECH", "Bangladesh Student Association"): {
        "file": "images/logos/citytech-bsa.webp",
        "directory_name": "Bangladesh Student Association (BSA)",
        "directory_college": "City Tech",
    },
    ("CITYTECH", "American Society of Civil Engineers"): {
        "file": "images/logos/citytech-asce.webp",
        "directory_name": "American Society of Civil Engineers",
        "directory_college": "City Tech",
    },
    ("CITYTECH", "Data Science and Technology Innovation Club"): {
        "file": "images/logos/citytech-dst.webp",
        "directory_name": "Data Science and Technology Innovation Club (DataScience)",
        "directory_college": "City Tech",
    },
    ("CITYTECH", "Economics Club"): {
        "file": "images/logos/citytech-econ.webp",
        "directory_name": "Economics Club",
        "directory_college": "City Tech",
    },
    ("BARUCH", "Actuarial Society"): {
        "file": "images/logos/baruch-actuarial.webp",
        "directory_name": "Actuarial Society",
        "directory_college": "Baruch College",
    },
    ("BARUCH", "American Marketing Association"): {
        "file": "images/logos/baruch-ama.webp",
        "directory_name": "American Marketing Association",
        "directory_college": "Baruch College",
    },
    ("BARUCH", "Association for Information Systems"): {
        "file": "images/logos/baruch-ais.webp",
        "directory_name": "Association for Information Systems",
        "directory_college": "Baruch College",
    },
    ("BARUCH", "Accounting Society"): {
        "file": "images/logos/baruch-accounting.webp",
        "directory_name": "Accounting Society",
        "directory_college": "Baruch College",
    },
    ("BARUCH", "Alternative Investment Club"): {
        "file": "images/logos/baruch-aic.webp",
        "directory_name": "Alternative Investment Club",
        "directory_college": "Baruch College",
    },
}


def logo_for(campus: str, name: str) -> dict[str, str] | None:
    record = ILLUSTRATIVE_LOGOS.get((campus, name))
    if record is None:
        return None
    return {
        **record,
        "status": "listed",
        "retrieved": DIRECTORY_RETRIEVED,
        "source_url": DIRECTORY_URL,
        "attribution": LOGO_ATTRIBUTION,
        "kind": "illustrative-demo",
    }
