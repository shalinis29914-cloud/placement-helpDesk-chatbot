from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.form["msg"].lower()

    # Simple rule-based chatbot logic
    if "hello" in user_input or "hi" in user_input:
        return "👋 Hello! I’m your Placement Helpdesk Assistant. How can I help you today?"
    elif "eligibility" in user_input:
        return "To be eligible for campus placements, you must have at least 60% aggregate and no active backlogs."
    elif "resume" in user_input:
        return "Your resume should be one page long with sections for Skills, Projects, and Achievements."
    elif "interview" in user_input:
        return "Be confident, know your resume well, and prepare HR and technical questions."
    elif "company" in user_input or "infosys" in user_input or "tcs" in user_input:
        return "Infosys and TCS generally look for students with strong aptitude and communication skills."
    elif "thank" in user_input:
        return "You're welcome! 😊 Wishing you success in your placements!"
    else:
        return "I'm not sure about that. Try asking about eligibility, resume, or interview tips."

if __name__ == "__main__":
    app.run(debug=True)
