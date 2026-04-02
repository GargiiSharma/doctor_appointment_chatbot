from agent import Agent

agent = Agent()
print("Doctor Appointment AI Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    
    response = agent.step(user_input)
    print("Agent: ",response)
    
    

