"""
Clinical Food & Drug Interaction Safety Watchdog for CliniSure.
Analyzes extracted clinical parameters to identify critical food-drug interactions,
over-the-counter (OTC) medication cautions, and nutritional contraindications.
"""

from typing import List, Dict, Any

CLINICAL_INTERACTION_RULES = {
    "anemia": [
        {
            "category": "Food & Beverage Interaction",
            "severity": "Moderate Caution",
            "icon": "☕",
            "title": "Tannin & Caffeine Absorption Block",
            "description": "Tea, coffee, and dark chocolate contain polyphenols and tannins that bind to dietary iron in the intestine, reducing non-heme iron absorption by up to 60%.",
            "actionable_precaution": "Avoid consuming tea or coffee within 2 hours before or after eating iron-rich meals or taking iron supplements."
        },
        {
            "category": "Nutrient Competition",
            "severity": "Moderate Caution",
            "icon": "🥛",
            "title": "Calcium vs. Iron Absorption Competition",
            "description": "Calcium and iron share the same cellular transport pathways (DMT1) in the duodenum. High calcium intake directly inhibits iron uptake.",
            "actionable_precaution": "Separate calcium supplements, antacids (Tums), and dairy products by at least 2 hours from your iron intake."
        },
        {
            "category": "Nutritional Synergy",
            "severity": "Beneficial Optimization",
            "icon": "🍊",
            "title": "Vitamin C Absorption Enhancer",
            "description": "Ascorbic acid (Vitamin C) reduces ferric iron (Fe3+) to highly soluble ferrous iron (Fe2+), quadrupling bioavailability.",
            "actionable_precaution": "Pair iron-rich foods with citrus fruits, bell peppers, or lemon water to maximize uptake."
        }
    ],

    "lipid": [
        {
            "category": "Drug-Food Interaction",
            "severity": "Critical Warning",
            "icon": "🍊",
            "title": "Grapefruit & Statin CYP3A4 Interaction",
            "description": "Grapefruit and Seville oranges contain furanocoumarins that block the intestinal enzyme CYP3A4. If prescribed cholesterol statins (Atorvastatin, Simvastatin), this causes toxic drug build-up in blood, increasing the risk of muscle breakdown (rhabdomyolysis).",
            "actionable_precaution": "Avoid consuming whole grapefruit or grapefruit juice if starting or taking statin cholesterol medications."
        },
        {
            "category": "Dietary Warning",
            "severity": "Moderate Caution",
            "icon": "🍳",
            "title": "Saturated & Industrial Trans-Fats",
            "description": "Hydrogenated oils and high-saturated animal fats directly downregulate LDL receptors in the liver, raising circulating atherogenic plaques.",
            "actionable_precaution": "Replace butter and palm oil with extra virgin olive oil, nuts, and omega-3 fatty acids."
        }
    ],

    "glucose": [
        {
            "category": "Medication Caution (Prescriptions)",
            "severity": "Moderate Caution",
            "icon": "💊",
            "title": "Corticosteroids & Glycemic Spikes",
            "description": "Common anti-inflammatory steroids (prednisone, hydrocortisone) stimulate hepatic gluconeogenesis and increase peripheral insulin resistance.",
            "actionable_precaution": "Always inform any doctor prescribing steroids or high-dose decongestants of your elevated fasting blood sugar or prediabetic status."
        },
        {
            "category": "Dietary Spike Warning",
            "severity": "High Caution",
            "icon": "🥤",
            "title": "Liquid Fructose & Refined Sugars",
            "description": "Sweetened beverages and high-fructose corn syrup bypass insulin regulation and are directly converted to visceral triglycerides in the liver.",
            "actionable_precaution": "Eliminate packaged fruit juices and sodas. Opt for water with infused mint or lemon."
        }
    ],

    "kidney": [
        {
            "category": "Over-The-Counter (OTC) Warning",
            "severity": "Critical Warning",
            "icon": "🚨",
            "title": "NSAID Pain Reliever Nephrotoxicity",
            "description": "Common OTC pain relievers (Ibuprofen, Advil, Naproxen, Diclofenac) block renal prostaglandins, constricting afferent arterioles and decreasing kidney filtration.",
            "actionable_precaution": "Avoid routine NSAID self-medication when kidney creatinine or eGFR is abnormal. Discuss acetaminophen (paracetamol) alternatives with your physician."
        }
    ],

    "thyroid": [
        {
            "category": "Supplement & Food Separation",
            "severity": "Critical Warning",
            "icon": "⏱️",
            "title": "Iron & Calcium Binding with Thyroid Medication",
            "description": "If your doctor prescribes thyroid replacement (Levothyroxine), oral calcium carbonate or ferrous sulfate binds strongly to the hormone in the gut, rendering it inactive.",
            "actionable_precaution": "Take Levothyroxine strictly on an empty stomach with plain water upon waking. Wait at least 4 hours before taking calcium, iron, or multivitamins."
        },
        {
            "category": "Dietary Interaction",
            "severity": "Moderate Caution",
            "icon": "🥬",
            "title": "Uncooked Goitrogenic Foods in High Volume",
            "description": "Large amounts of raw cruciferous vegetables (raw cabbage, raw kale, uncooked soy) contain goitrins that can inhibit thyroid iodine uptake.",
            "actionable_precaution": "Cooking or steaming cruciferous vegetables neutralizes goitrogenic compounds, making them completely safe and healthy to eat."
        }
    ],

    "cardiology": [
        {
            "category": "Over-The-Counter (OTC) Warning",
            "severity": "Critical Warning",
            "icon": "⚠️",
            "title": "Oral Cold Decongestants (Pseudoephedrine)",
            "description": "Common cold, cough, and sinus medications containing pseudoephedrine or phenylephrine cause systemic vasoconstriction, dangerously spiking arterial blood pressure.",
            "actionable_precaution": "Look for 'HBP' (High Blood Pressure safe) labeled cold medicines. Always check OTC packaging for pseudoephedrine warnings."
        },
        {
            "category": "Dietary Sodium Precaution",
            "severity": "High Caution",
            "icon": "🧂",
            "title": "Intravascular Volume Expansion (Excess Sodium)",
            "description": "Elevated sodium intake expands extracellular fluid volume, directly straining the left ventricular myocardium (LVH).",
            "actionable_precaution": "Restrict dietary sodium to under 1,500 - 2,000 mg/day (less than 1 level teaspoon of table salt across all daily meals)."
        }
    ],

    "liver": [
        {
            "category": "Over-The-Counter (OTC) Warning",
            "severity": "Critical Warning",
            "icon": "💊",
            "title": "Acetaminophen (Paracetamol) Dose Ceiling",
            "description": "In the presence of elevated liver enzymes (ALT/AST) or fatty liver, hepatic glutathione stores are reduced, increasing vulnerability to acetaminophen metabolite (NAPQI) toxicity.",
            "actionable_precaution": "Never exceed 2,000 mg (2 grams) of acetaminophen daily, and avoid combining multiple OTC medications that contain hidden acetaminophen."
        },
        {
            "category": "Dietary & Lifestyle Toxin",
            "severity": "Critical Warning",
            "icon": "🍷",
            "title": "Alcohol & Hepatic Triglyceride Accumulation",
            "description": "Alcohol metabolism competitively halts fatty acid oxidation in hepatocytes, directly accelerating hepatic steatosis (fatty liver).",
            "actionable_precaution": "Strictly minimize or eliminate alcohol consumption until repeat liver enzyme tests confirm full normalization."
        }
    ],

    "pulmonology": [
        {
            "category": "Respiratory Care Precaution",
            "severity": "Moderate Caution",
            "icon": "💨",
            "title": "Sedative & Sleep Aid Hypoventilation",
            "description": "With shallow-breathing atelectasis at the lung bases, heavy sedatives or sleeping pills can suppress the respiratory drive, worsening basilar alveolar collapse.",
            "actionable_precaution": "Practice voluntary deep diaphragmatic breathing and avoid unprescribed sedatives while clearing bronchial congestion."
        }
    ]
}

def analyze_interactions(report_text: str, report_title: str = "") -> List[Dict[str, Any]]:
    """Identifies relevant clinical interactions based on detected diagnostic entities."""
    text_lower = (report_text + " " + report_title).lower()
    active_warnings = []

    # Anemia check
    if any(k in text_lower for k in ["anemia", "hemoglobin", "hct", "mcv", "ferritin", "iron"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["anemia"])

    # Lipid check
    if any(k in text_lower for k in ["lipid", "cholesterol", "triglyceride", "ldl", "vldl"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["lipid"])

    # Glucose / Diabetes check
    if any(k in text_lower for k in ["glucose", "sugar", "hba1c", "prediabetes", "glycemia"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["glucose"])

    # Kidney check
    if any(k in text_lower for k in ["creatinine", "gfr", "kidney", "renal", "bun", "urea"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["kidney"])

    # Thyroid check
    if any(k in text_lower for k in ["thyroid", "tsh", "ft4", "ft3", "hashimoto"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["thyroid"])

    # Cardiology check
    if any(k in text_lower for k in ["ecg", "echo", "lvh", "ejection fraction", "cardiac", "hypertension"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["cardiology"])

    # Liver check
    if any(k in text_lower for k in ["liver", "alt", "ast", "transaminitis", "steatosis", "hepat"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["liver"])

    # Pulmonology check
    if any(k in text_lower for k in ["x-ray", "radiograph", "atelectasis", "pneumonia", "lung", "chest"]):
        active_warnings.extend(CLINICAL_INTERACTION_RULES["pulmonology"])

    # Default general wellness warning if no specific conditions trigger
    if not active_warnings:
        active_warnings.append({
            "category": "General Medication Precaution",
            "severity": "Standard Precaution",
            "icon": "💊",
            "title": "Physician Review of Supplements & OTCs",
            "description": "Dietary supplements, herbal extracts, and over-the-counter medications can influence blood chemistry and laboratory values.",
            "actionable_precaution": "Bring a complete list of all vitamins, herbal remedies, and medications you take to your physician consultation."
        })

    return active_warnings
