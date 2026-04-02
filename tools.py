import datetime

DOCTORS = {
    
    "Dr. Smith": "Cardiologist",
    "Dr. Lee": "Dermatologist",
    "Dr. Patel": "General Physician",
    "Dr. Kumar": "Neurologist"
}

APPOINTMENTS = []

def check_availability(doctor_name):
    now = datetime.datetime.now()
    booked_slots = [a["datetime"] for a in APPOINTMENTS if a["doctor"] == doctor_name]
    next_hour = now.replace(minute=0, second=0, microsecond=0) + datetime.timedelta(hours=1)
    for i in range(8):
        slot = next_hour + datetime.timedelta(hours=i)
        if slot not in booked_slots:
            return f"Next available slot for {doctor_name}: {slot.strftime('%Y-%m-%d %H:%M')}"
    return f"No slots available today for {doctor_name}"

def book_appointment(patient_name, doctor_name, date_time_str):
    APPOINTMENTS.append({
        "patient": patient_name,
        "doctor": doctor_name,
        "datetime": date_time_str
    })
    return f"Appointment booked for{patient_name} with {doctor_name} at{date_time_str}" 

def cancel_appointment(patient_name, doctor_name):
    global APPOINTMENTS
    for a in APPOINTMENTS:
        if a["patient"] == patient_name and a["doctor"] == doctor_name:
            APPOINTMENTS.remove(a)
            return f"Appointment for {patient_name} with {doctor_name} has been cancelled"
    return "No matching appointment found"

SYMPTOM_DOCTOR_MAP = {
    "chest pain": "Dr. Smith",
    "rash": "Dr. Lee",
    "headache": "Dr. Kumar",
    "fever": "Dr. Patel",
    "back pain": "Dr. Patel"
}

def suggest_doctor(symptoms):
    symptoms_list = [s.strip().lower() for s in symptoms.split(",")]
    suggested = []
    for symptom in symptoms_list:
        if symptom in SYMPTOM_DOCTOR_MAP:
            suggested.append(SYMPTOM_DOCTOR_MAP[symptom])
    if suggested:
        return f"Based on symptoms, you can consult: {', '.join(set(suggested))}"
    else:
        return "No specific doctor found for the symptoms. You can see a General Physician."

TOOLS = {
    "check_availability": check_availability,
    "book_appointment": book_appointment,
    "cancel_appointment": cancel_appointment,
    "suggest_doctor": suggest_doctor
}