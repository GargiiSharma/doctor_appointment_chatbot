from groq import Groq
import json
from tools import TOOLS
from dotenv import load_dotenv
import os

load_dotenv('.env')
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables!")
client = Groq(api_key=api_key)



class Agent:

    def __init__(self):

        self.messages = [

            {

                "role": "system",

                "content": (

                    "You are a Doctor Appointment AI Assistant. "

                    "You can interact with patients, ask about symptoms, "

                    "check doctor availability, book or cancel appointments. "

                    "If a tool is needed, respond in JSON like:\n"

                    "{\"tool\": \"tool_name\", \"input\": \"value\"}"

                )

            }

        ]

        

    def step(self, user_input):    

        self.messages.append({"role": "user", "content": user_input})

        

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=self.messages,
            temperature=0.5
        )

        

        content = response.choices[0].message.content

        

        try:

            action = json.loads(content)

            tool_name = action["tool"]

            tool_input = action.get("input","")

            

            if tool_name in ["book_appointment","cancel_appointment"]:

                tool_input = json.loads(tool_input)

                result = TOOLS[tool_name](**tool_input)

                

            else:

                result = TOOLS[tool_name](tool_input)

                

            self.messages.append({"role": "assistant", "content": f"Tool result: {result}"})

            return f"[Tool used : {tool_name}]→ {result}"

        

        except Exception:    

            self.messages.append({"role": "assistant", "content": content})

            return content