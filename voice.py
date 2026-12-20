def get_telugu_summary(level, disease):
    if level == "RED":
        return f"Pramaadam! {disease}. Ventane hospital ki vellandi."
    elif level == "YELLOW":
        return f"Jagratha. {disease}. 24 gantala lo PHC ki vellandi."
    else:
        return f"Bhaya padakandi. {disease}. Intlo rest teesukondi."