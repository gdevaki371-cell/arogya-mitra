# triage.py - The Brain of DOCTOR IN A PEN DRIVE

def check_triage(selected_symptoms, fever_days):
    symptoms = " ".join(selected_symptoms).lower()

    # RULE 1: EMERGENCY - RED
    if "difficulty breathing" in symptoms or "chest pain" in symptoms or "snake bite" in symptoms:
        return {
            "level": "RED",
            "disease": "EMERGENCY - Needs Immediate Hospital",
            "action": "Go to Hospital NOW / Call 108",
            "do": "Keep patient calm, Keep limb still if snake bite",
            "dont": "Do NOT wait, Do NOT cut wound",
            "confidence": 95,
            "color": "#FF2D2D"
        }

    # RULE 2: DENGUE RISK
    if "fever" in symptoms and "headache" in symptoms and "red spots" in symptoms and fever_days >= 3:
        return {
            "level": "YELLOW",
            "disease": "Dengue Risk",
            "action": "Go to PHC in 24 hrs for Blood Test",
            "do": "Drink ORS, Water, Rest",
            "dont": "Do NOT take antibiotics without doctor",
            "confidence": 82,
            "color": "#FFC700"
        }

    # RULE 3: TYPHOID RISK
    if "fever" in symptoms and fever_days >= 4 and "stomach pain" in symptoms:
        return {
            "level": "YELLOW",
            "disease": "Typhoid Risk",
            "action": "Go to PHC in 24 hrs",
            "do": "Drink Clean Water, Rest",
            "dont": "Do NOT eat outside food",
            "confidence": 78,
            "color": "#FFC700"
        }

    # RULE 4: JAUNDICE
    if "yellow eyes" in symptoms or "yellow urine" in symptoms:
        return {
            "level": "YELLOW",
            "disease": "Jaundice Risk",
            "action": "Go to PHC in 24 hrs for Liver Test",
            "do": "Drink Glucose Water, Rest",
            "dont": "Do NOT eat oily food",
            "confidence": 80,
            "color": "#FFC700"
        }

    # RULE 5: VIRAL FEVER
    if "fever" in symptoms and fever_days <= 2:
        return {
            "level": "GREEN",
            "disease": "Viral Fever - Likely",
            "action": "Home Care + Monitor for 2 days",
            "do": "Rest, Warm Water, Monitor Temp every 4 hrs",
            "dont": "Do NOT take antibiotics",
            "confidence": 85,
            "color": "#00C853"
        }

    # DEFAULT
    return {
        "level": "YELLOW",
        "disease": "Needs PHC Check",
        "action": "Visit PHC for proper checkup",
        "do": "Note all symptoms and show to doctor",
        "dont": "Do NOT self-medicate",
        "confidence": 60,
        "color": "#FFC700"
    }

def get_nearest_hospital(area="Tirupati"):
    import pandas as pd
    try:
        df = pd.read_csv("data/hospitals.csv")
        return df.head(3).to_dict('records')
    except:
        return [{"Name": "SVIMS Tirupati", "Phone": "0877-2287777", "Distance_KM": 2}]