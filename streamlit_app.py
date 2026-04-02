import streamlit as st
from agent import Agent
from tools import DOCTORS, APPOINTMENTS
import json

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.agent = Agent()

# Page configuration
st.set_page_config(
    page_title="Doctor Appointment Chatbot",
    page_icon="🩺",
    layout="wide"
)

# Sidebar with doctor information and quick actions
with st.sidebar:
    st.header("🏥 Available Doctors")
    for doctor, specialty in DOCTORS.items():
        st.write(f"**{doctor}**")
        st.write(f"📋 {specialty}")
        st.write("---")
    
    st.header("📅 Quick Actions")
    if st.button("Check All Availability"):
        st.session_state.messages.append({"role": "user", "content": "Show me available appointment slots for all doctors"})
        st.rerun()
    
    if st.button("Book Appointment"):
        st.session_state.messages.append({"role": "user", "content": "I want to book an appointment"})
        st.rerun()
    
    if st.button("Cancel Appointment"):
        st.session_state.messages.append({"role": "user", "content": "I need to cancel an appointment"})
        st.rerun()
    
    st.header("📋 Current Appointments")
    if APPOINTMENTS:
        for apt in APPOINTMENTS:
            st.write(f"👤 {apt['patient']}")
            st.write(f"👨‍⚕️ {apt['doctor']}")
            st.write(f"⏰ {apt['datetime']}")
            st.write("---")
    else:
        st.write("No appointments scheduled")

# Main content area
col1, col2 = st.columns([3, 1])

with col1:
    # Header
    st.title("🩺 Doctor Appointment AI Assistant")
    st.markdown("Chat with our AI assistant to book appointments, check availability, or get doctor recommendations.")

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("How can I help you today?"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            response = st.session_state.agent.step(prompt)
            st.markdown(response)
        
        # Add assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})

with col2:
    st.header("💡 Tips")
    st.write("• Mention symptoms to get doctor recommendations")
    st.write("• Ask about specific doctor availability")
    st.write("• Provide date/time for booking")
    st.write("• Include patient name for appointments")
    
    st.header("📞 Example Questions")
    st.write('"I have chest pain"')
    st.write('"Is Dr. Smith available today?"')
    st.write('"Book appointment with Dr. Patel for tomorrow"')
    st.write('"Cancel my appointment with Dr. Lee"')
