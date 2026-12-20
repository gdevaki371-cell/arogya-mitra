import streamlit as st
import os
from datetime import date
from triage import check_triage, get_nearest_hospital
from voice import get_telugu_summary

def check_internet():
    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except:
        return False

is_online = check_internet()
st.set_page_config(page_title="AROGYA MITRA", page_icon="🩺")
st.title("🩺 AROGYA MITRA")
st.write("Your Health Friend | Mee Arogya Sneham")
if is_online:
    st.success("🌐 ONLINE MODE: ON - Voice + Live Data Enabled")
else:
    st.warning("📴 OFFLINE MODE: ON - All Core Features Working")
st.warning("DISCLAIMER: Screening Assistant, not a Doctor. Visit PHC for final diagnosis.")

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs(["🏥 Triage", "⚖️ BMI", "💉 Vaccination", "💊 Medicine", "📸 Photo Check", "🎙️ Voice Doctor", "📋 History", "🌐 Online Info"])

with tab1:
    st.subheader("Emergency Quick Mode")
    c1, c2, c3 = st.columns(3)
    if c1.button("Snake Bite"):
        st.error("SNAKE BITE: Keep limb still, Don't cut wound, Call 108 NOW.")
    if c2.button("Pregnancy Help"):
        st.success("MOTHER MODE: If bleeding / severe headache -> RED - Go to Hospital NOW.")
    if c3.button("Child Fever"):
        st.info("CHILD MODE: Check temp every 4 hrs, Give ORS, If fever >3 days -> Go to PHC.")
    st.subheader("1. Patient Details")
    name = st.text_input("Patient Name", "Ramesh")
    age = st.number_input("Age", 1, 100, 12)
    area = st.selectbox("Area", ["Tirupati", "Puttur", "Chittoor", "Srikalahasti"])
    fever_days = st.slider("How many days Fever?", 0, 7, 3)
    st.subheader("2. Select Symptoms")
    symptoms_list = ["Fever", "Headache", "Red Spots", "Vomiting", "Stomach Pain", "Cold", "Body Pain", "Difficulty Breathing", "Chest Pain", "Yellow Eyes", "Yellow Urine", "Snake Bite"]
    selected = st.multiselect("Symptoms:", symptoms_list, default=["Fever", "Headache"])
    if st.button("CHECK NOW"):
        result = check_triage(selected, fever_days)
        hospitals = get_nearest_hospital(area)
        telugu_text = get_telugu_summary(result['level'], result['disease'])
        st.subheader(f"TRIAGE: {result['level']}")
        st.write(f"**Disease:** {result['disease']}")
        st.write(f"**Confidence:** {result['confidence']}%")
        st.write(f"**Action:** {result['action']}")
        st.write(f"**DO:** {result['do']}")
        st.write(f"**DONT:** {result['dont']}")
        st.write(f"**Telugu:** {telugu_text}")
        st.subheader("Nearest Hospitals")
        for h in hospitals:
            st.write(f"{h['Name']} - {h['Distance_KM']} KM - {h['Phone']}")
        if result['level'] == "RED":
            st.error("EMERGENCY - Call 108 NOW")
        report_text = f"AROGYA MITRA Report\nPatient: {name}, Age: {age}, Triage: {result['level']} - {result['disease']}, Action: {result['action']}"
        st.download_button("Download Report", report_text, file_name="arogya_mitra_report.txt")
        if st.button("Save Patient to History"):
            with open("history.txt", "a", encoding="utf-8") as f:
                f.write(f"{date.today()} | {name} | Age {age} | {result['level']} - {result['disease']} | {area}\n")
            st.success("Saved!")
    st.subheader("How to Make ORS")
    st.write("1 Litre Clean Water + 6 spoons Sugar + 1/2 spoon Salt.")

with tab2:
    st.subheader("⚖️ BMI + Nutrition Calculator")
    h = st.number_input("Height in cm", 50, 200, 150)
    w = st.number_input("Weight in kg", 5, 150, 40)
    if st.button("Calculate BMI"):
        bmi = w / ((h/100)**2)
        st.write(f"**Your BMI: {bmi:.1f}**")
        if bmi < 18.5:
            st.warning("Underweight - Eat Ragi, Eggs, Milk, Groundnuts daily.")
        elif bmi < 25:
            st.success("Normal - Great! Continue healthy food.")
        elif bmi < 30:
            st.warning("Overweight - Walk 30 mins daily, Less rice, More vegetables.")
        else:
            st.error("Obese - Please visit PHC for checkup.")

with tab3:
    st.subheader("💉 Child Vaccination Tracker")
    child_age = st.number_input("Child Age in Months", 0, 60, 12)
    if st.button("Check Vaccines"):
        if child_age < 2:
            st.info("DUE: BCG + Hepatitis B + OPV-0 at birth.")
        elif child_age < 10:
            st.info("DUE: DPT + Polio + Hib doses. Check Mamta Card.")
        elif child_age < 16:
            st.warning("DUE: Measles Vaccine (9-12 months) - VERY IMPORTANT. Go to PHC this week!")
        else:
            st.success("DUE: DPT Booster + Vitamin A. Check if done.")

with tab4:
    st.subheader("💊 Medicine Dose Helper")
    st.warning("Only for general info. Confirm with ASHA / PHC.")
    weight = st.number_input("Child Weight in kg", 2, 80, 12)
    med = st.selectbox("Medicine", ["Paracetamol (Fever)", "ORS (Loose Motion)", "Cetirizine (Cold/Allergy)"])
    if st.button("Get Dose"):
        if "Paracetamol" in med:
            st.success(f"Dose: {weight*15} mg Paracetamol - Every 6 hrs after food. Max 4 times/day.")
        elif "ORS" in med:
            st.success("Give ORS: Small sips every 15 mins. 1 Litre = 6 spoons sugar + 1/2 spoon salt.")
        else:
            st.success(f"Dose: For {weight}kg - 2.5ml Cetirizine syrup once daily.")

with tab5:
    st.subheader("📸 Eye / Skin Photo Check")
    st.warning("SCREENING ONLY, not diagnosis.")
    photo_type = st.selectbox("What photo is this?", ["Eye Photo", "Skin Photo / Rash", "Tongue Photo"])
    uploaded = st.file_uploader("Upload Photo", type=["jpg", "png", "jpeg"])
    if uploaded is not None:
        st.image(uploaded, caption="Uploaded Photo", use_container_width=True)
        st.success("Photo Uploaded!")
        if photo_type == "Eye Photo":
            q1 = st.checkbox("Eye is Red?")
            q2 = st.checkbox("Yellow colour in eye?")
            if st.button("Check Eye Result"):
                if q2:
                    st.error("YELLOW EYES = Possible Jaundice - RED - Go to PHC TODAY.")
                elif q1:
                    st.warning("RED EYE - YELLOW - Possible Infection. Visit PHC in 24 hrs.")
                else:
                    st.success("GREEN - Eye looks normal.")
        elif photo_type == "Skin Photo / Rash":
            s1 = st.checkbox("Red Spots / Rash?")
            s2 = st.checkbox("Fever also?")
            if st.button("Check Skin Result"):
                if s1 and s2:
                    st.error("RED SPOTS + FEVER = Possible Dengue - RED - Go to PHC NOW.")
                else:
                    st.success("GREEN - Keep skin clean, observe 1 day.")
        else:
            t1 = st.checkbox("Tongue is very pale?")
            if st.button("Check Tongue Result"):
                if t1:
                    st.warning("PALE TONGUE = Possible Anaemia. Eat green leafy, Jaggery. Visit PHC.")
                else:
                    st.success("GREEN - Tongue looks normal.")

with tab6:
    st.subheader("🎙️ Voice Doctor - Prescription")
    if is_online:
        st.success("🌐 Internet ON - Real Telugu Voice Enabled!")
    else:
        st.info("📴 Offline - Text Prescription Ready.")
    v_name = st.text_input("Patient Name", "Ramesh", key="vname")
    v_symptoms = st.multiselect("Select Symptoms:", ["Fever", "Cold", "Headache", "Body Pain", "Vomiting", "Loose Motion", "Cough"], default=["Fever"], key="vsym")
    v_lang = st.selectbox("Voice Language:", ["Telugu + English", "English Only", "Telugu Only"])
    if st.button("🎙️ SPEAK PRESCRIPTION"):
        if "Fever" in v_symptoms:
            med_text = "Paracetamol 650mg, 1 tablet after food, every 6 hours. Drink more water, take rest."
            telugu_med = "Paracetamol tablet, aahara tharvatha, 6 gantala ki okasari. Neellu ekkuva thagandi."
        elif "Cold" in v_symptoms or "Cough" in v_symptoms:
            med_text = "Cetirizine 10mg, 1 tablet at night. Steam inhalation twice daily."
            telugu_med = "Cetirizine tablet, rathri okasari. Aaviri pattukondi."
        else:
            med_text = "ORS every 15 minutes, small sips. No spicy food."
            telugu_med = "ORS koncham koncham ga thapandi."
        st.success(f"**Prescription for {v_name}:**")
        # --- BROWSER VOICE (works on Cloud) ---
import streamlit.components.v1 as components

voice_text = f"{medicine}. {dosage}. {instructions}. {telugu_text}"
voice_html = f"""
<button onclick="speak()" style="padding:12px 20px; background:#25D366; color:white; border:none; border-radius:10px; font-size:16px; cursor:pointer;">🔊 Speak Prescription</button>
<script>
function speak(){{
  var msg = new SpeechSynthesisUtterance(`{voice_text}`);
  msg.lang = 'te-IN';
  msg.rate = 0.9;
  window.speechSynthesis.speak(msg);
}}
</script>
"""
components.html(voice_html, height=60)
        st.write(f"💊 {med_text}")
        st.write(f"🗣️ Telugu: {telugu_med}")
        try:
            from gtts import gTTS
            import io
            speak_text = f"{v_name}, {med_text} Telugu lo: {telugu_med}"
            lang_code = "te" if v_lang == "Telugu Only" else "en"
            tts = gTTS(text=speak_text, lang=lang_code)
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
            st.audio(audio_bytes, format="audio/mp3")
            st.info("🔊 Press Play to listen!")
        except Exception:
            st.warning("Voice needs internet. Text prescription ready above.")

with tab7:
    st.subheader("📋 Saved Patient History")
    if os.path.exists("history.txt"):
        with open("history.txt", encoding="utf-8") as f:
            data = f.read()
        st.text(data)
        st.download_button("Download Full History", data, file_name="arogya_mitra_history.txt")
    else:
        st.info("No patients saved yet. Do Triage Check and click Save Patient.")

with tab8:
    st.subheader("🌐 Online Health Info")
    if not is_online:
        st.warning("📴 You are offline. This section needs internet. Other 7 features work offline!")
    else:
        st.success("🌐 You are Online! Extra features unlocked.")
    st.write("1. 🎙️ Speak real Telugu voice prescription")
    st.write("2. 🔍 Search health schemes - Ayushman Bharat")
    st.write("3. 📞 Call 108 / 104 Helpline")
    st.link_button("📞 104 Health Helpline Info", "https://nhm.gov.in")
    st.link_button("🗺️ Find Nearest PHC on Maps", "https://www.google.com/maps/search/PHC+near+Tirupati")
    st.link_button("🏥 Ayushman Bharat Info", "https://pmjay.gov.in")
