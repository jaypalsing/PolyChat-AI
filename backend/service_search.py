
import json
import os

from typing import (
    List,
    Optional,
    Dict
)

from rapidfuzz import fuzz

# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

SERVICES_FILE = os.path.join(
    BASE_DIR,
    "data",
    "services.json"
)



# =========================================================
# ADVANCED CATEGORY KEYWORDS
# =========================================================

CATEGORY_KEYWORDS = {

    # =====================================================
    # HOSPITAL SERVICES
    # =====================================================

    "hospital": [

        # -------------------------------------------------
        # ENGLISH
        # -------------------------------------------------

        "hospital",
        "hospitals",
        "hospital list",
        "list of hospitals",
        "show hospitals",
        "show all hospitals",
        "find hospital",
        "nearest hospital",
        "nearby hospital",
        "medical",
        "medical center",
        "medical service",
        "clinic",
        "doctor",
        "emergency",
        "healthcare",
        "health center",
        "multi speciality hospital",
        "private hospital",
        "government hospital",
        "best hospital",

        # -------------------------------------------------
        # HINDI
        # -------------------------------------------------

        "अस्पताल",
        "अस्पताल सूची",
        "सभी अस्पताल",
        "नजदीकी अस्पताल",
        "हॉस्पिटल",
        "डॉक्टर",
        "क्लिनिक",
        "चिकित्सा केंद्र",
        "सरकारी अस्पताल",
        "प्राइवेट अस्पताल",

        # -------------------------------------------------
        # MARATHI
        # -------------------------------------------------

        "रुग्णालय",
        "हॉस्पिटल",
        "हॉस्पिटल यादी",
        "सर्व हॉस्पिटल",
        "जवळचे हॉस्पिटल",
        "डॉक्टर",
        "क्लिनिक",
        "आरोग्य केंद्र",
        "सरकारी हॉस्पिटल",
        "खाजगी हॉस्पिटल"
    ],

    # =====================================================
    # SCHOOL SERVICES
    # =====================================================

    "school": [

        # English
        "school",
        "schools",
        "school list",
        "list of schools",
        "show schools",
        "show all schools",
        "nearest school",
        "nearby school",
        "education",
        "academy",
        "college",
        "public school",
        "private school",
        "best school",
        "educational institute",

        # Hindi
        "विद्यालय",
        "स्कूल",
        "स्कूल सूची",
        "सभी स्कूल",
        "नजदीकी स्कूल",
        "कॉलेज",

        # Marathi
        "शाळा",
        "शाळांची यादी",
        "सर्व शाळा",
        "जवळची शाळा",
        "कॉलेज"
    ],

    # =====================================================
    # BANK SERVICES
    # =====================================================

    "bank": [

        # English
        "bank",
        "banks",
        "bank list",
        "list of banks",
        "show banks",
        "show all banks",
        "nearest bank",
        "nearby bank",
        "atm",
        "finance",
        "financial service",
        "loan",
        "money transfer",
        "cash deposit",
        "banking service",

        # Hindi
        "बैंक",
        "बैंक सूची",
        "नजदीकी बैंक",
        "एटीएम",
        "वित्त सेवा",

        # Marathi
        "बँक",
        "बँक यादी",
        "जवळची बँक",
        "एटीएम",
        "आर्थिक सेवा"
    ],

    # =====================================================
    # POLICE STATION SERVICES
    # =====================================================

    "police_station": [

        # English
        "police",
        "police station",
        "police stations",
        "show police station",
        "list of police stations",
        "nearest police station",
        "nearby police",
        "station",
        "thana",
        "law enforcement",
        "security office",

        # Hindi
        "पुलिस",
        "पुलिस स्टेशन",
        "थाना",
        "नजदीकी पुलिस स्टेशन",

        # Marathi
        "पोलीस",
        "पोलीस स्टेशन",
        "जवळचे पोलीस स्टेशन"
    ],

    # =====================================================
    # HOTEL SERVICES
    # =====================================================

    "hotel": [

        # English
        "hotel",
        "hotels",
        "hotel list",
        "list of hotels",
        "show hotels",
        "show all hotels",
        "nearest hotel",
        "nearby hotel",
        "stay",
        "lodge",
        "restaurant",
        "accommodation",
        "room booking",
        "resort",
        "guest house",
        "best hotel",

        # Hindi
        "होटल",
        "होटल सूची",
        "नजदीकी होटल",
        "रेस्टोरेंट",
        "लॉज",

        # Marathi
        "हॉटेल",
        "हॉटेल यादी",
        "जवळचे हॉटेल",
        "लॉज",
        "रेस्टॉरंट"
    ],

    # =====================================================
    # PHARMACY SERVICES
    # =====================================================

    "pharmacy": [

        # English
        "pharmacy",
        "pharmacies",
        "pharmacy list",
        "medical store",
        "medicine",
        "chemist",
        "drug store",
        "show pharmacy",
        "list of pharmacies",
        "nearest pharmacy",
        "nearby medical store",
        "medicine shop",
        "24 hour pharmacy",

        # Hindi
        "फार्मेसी",
        "मेडिकल",
        "दवा दुकान",
        "मेडिकल स्टोर",
        "नजदीकी मेडिकल",

        # Marathi
        "औषध दुकान",
        "मेडिकल स्टोअर",
        "केमिस्ट",
        "जवळचे मेडिकल"
    ]
}
 
# =========================================================
# LOAD SERVICES
# =========================================================

def load_services() -> List[Dict]:

    """
    Load services data from JSON file.
    """

    try:

        with open(
            SERVICES_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            services = json.load(file)

        return services

    except Exception as e:

        print(f"Error loading services: {e}")

        return []

# =========================================================
# DETECT CATEGORY
# =========================================================
 
def detect_category(text: str) -> Optional[str]:

    """
    Detect service category from user query.
    """

    text_lower = text.lower().strip()

    # =====================================================
    # ADVANCED KEYWORD SEARCH
    # =====================================================

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            keyword_lower = keyword.lower()

            # =============================================
            # DIRECT CONTAINS
            # =============================================

            if keyword_lower in text_lower:
                return category

            # =============================================
            # TOKEN MATCHING
            # =============================================

            text_words = text_lower.split()

            if keyword_lower in text_words:
                return category

    # =====================================================
    # FUZZY MATCHING
    # =====================================================

    best_category = None
    best_score = 0

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            score = fuzz.partial_ratio(
                text_lower,
                keyword.lower()
            )

            if score > best_score:

                best_score = score
                best_category = category

    # =====================================================
    # CONFIDENCE THRESHOLD
    # =====================================================

    if best_score >= 70:
        return best_category

    return None
 

    # =====================================================
    # CONFIDENCE THRESHOLD
    # =====================================================

    if best_score >= 75:
        return best_category

    return None

# =========================================================
# GET SERVICES BY CATEGORY
# =========================================================

def get_services_by_category(
    category: str
) -> List[Dict]:

    """
    Return all services for a category.
    """

    services = load_services()

    filtered_services = [

        item for item in services

        if item["category"] == category
    ]

    return filtered_services

# =========================================================
# GET SERVICE BY NAME
# =========================================================

def get_service_by_name(
    query: str
) -> Optional[Dict]:

    """
    Find service using exact or fuzzy matching.
    """

    services = load_services()

    query_lower = query.lower().strip()

    # =====================================================
    # EXACT MATCH
    # =====================================================

    for item in services:

        service_name = item["name"].lower()

        if (
            service_name in query_lower or
            query_lower in service_name
        ):

            return item

    # =====================================================
    # FUZZY MATCH
    # =====================================================

    best_item = None
    best_score = 0

    for item in services:

        score = fuzz.partial_ratio(
            query_lower,
            item["name"].lower()
        )

        if score > best_score:

            best_score = score
            best_item = item

    # =====================================================
    # CONFIDENCE THRESHOLD
    # =====================================================

    if best_score >= 75:
        return best_item

    return None

# =========================================================
# FORMAT SERVICE LIST
# =========================================================

 
def format_service_list(
    category: str,
    services: List[Dict]
) -> str:

    """
    Format category service list response.
    """

    category_name = (
        category
        .replace("_", " ")
        .title()
    )

    # =====================================================
    # NO SERVICES FOUND
    # =====================================================

    if not services:

        return (
            f"Sorry, I could not find any "
            f"{category_name} services right now."
        )

    # =====================================================
    # HEADER
    # =====================================================

    lines = [
        f"📌 Here are some {category_name} options:\n"
    ]

    # =====================================================
    # SERVICE LIST
    # =====================================================

    for idx, item in enumerate(
        services,
        start=1
    ):

        lines.append(
            f"\n{idx}. 🏢 {item['name']}"
        )

        lines.append(
            f"📍 Address: {item['address']}"
        )

    # =====================================================
    # EXAMPLE QUESTIONS
    # =====================================================

    sample_service = services[0]["name"]

    lines.append("\n💡 You can also ask:\n")

    lines.append(
        f"• Address of {sample_service}"
    )

    lines.append(
        f"• Phone number of {sample_service}"
    )

    lines.append(
        f"• Location of {sample_service}"
    )

    # =====================================================
    # FINAL RESPONSE
    # =====================================================

    return "\n".join(lines)
 

# =========================================================
# FORMAT SERVICE DETAILS
# =========================================================

def format_service_details(
    service: Dict
) -> str:

    """
    Format detailed service response.
    """

    return (

        f"🏢 {service['name']}\n\n"

        f"📂 Category: "
        f"{service['category'].replace('_', ' ').title()}\n\n"

        f"📍 Address: "
        f"{service['address']}\n\n"

        f"📞 Phone: "
        f"{service['phone']}\n\n"

        f"🌐 Location: "
        f"{service['location']}"
    )
 