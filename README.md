# 🩺 Doctor Appointment AI Chatbot

A intelligent doctor appointment booking system powered by AI with a beautiful Streamlit web interface.

## Features

- 🤖 **AI-Powered Chat**: Natural conversation for booking appointments
- 📅 **Appointment Management**: Book, cancel, and check availability
- 🏥 **Doctor Recommendations**: Get doctor suggestions based on symptoms
- 💬 **Beautiful Web Interface**: Modern Streamlit UI with sidebar
- 🚀 **Fast Responses**: Powered by Groq API for lightning-fast AI
- 🔒 **Secure**: API keys properly managed with environment variables

## Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/doctor-appointment-chatbot.git
   cd doctor-appointment-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your Groq API key
   ```

4. **Run the app**
   ```bash
   streamlit run streamlit_app.py
   ```

## Available Doctors

- Dr. Smith - Cardiologist
- Dr. Lee - Dermatologist  
- Dr. Patel - General Physician
- Dr. Kumar - Neurologist

## Usage Examples

- "I have chest pain" → Get doctor recommendation
- "Check availability for Dr. Smith" → See available slots
- "Book appointment with Dr. Patel for tomorrow at 2 PM" → Book appointment
- "Cancel my appointment with Dr. Lee" → Cancel appointment

## Technology Stack

- **Frontend**: Streamlit
- **AI**: Groq API (Llama 3)
- **Backend**: Python
- **API Management**: python-dotenv

## Project Structure

```
doctor-appointment-chatbot/
├── streamlit_app.py    # Main web interface
├── agent.py           # AI agent logic
├── tools.py           # Appointment management tools
├── .env               # Environment variables (hidden)
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## Contributing

Feel free to submit issues and enhancement requests!

## License

MIT License
