# Chatbot logic
import re
"""Option B: Simple Chatbot Logic (No AI API Required) 

Write a basic chatbot logic flow that: 

Accepts a user question 
Matches it to predefined intents (e.g. status query, document request) 
Returns an appropriate response 
This can be: 

Rule-based (if/else, keyword matching) 
Pseudocode if needed 


Requirements 

Use clear, readable code 
Include comments explaining your logic 
Assume this will be maintained by someone else 
Include brief notes on how this could be extended using an AI API (e.g. OpenAI) """
#----------------------------------Chatbot Funtions------------------------

# Function 1: Email Update Workflow
def handle_email_update():
    """Validates and processes an email change request."""
    new_email = input("[Bot]: Please enter the new email address: ").strip()
    
    # Simple regex check for syntax validation
    if re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', new_email):
        print(f"[Bot]: Format valid. A verification link has been sent to {new_email}.")
        print("[Bot]: Once verified, the database will be updated automatically.")
    else:
        print("[Bot]: Error: Invalid email format. Please try again.")

# Function 2: Document Request Workflow
def handle_document_request():
    """Accepts a file name and returns the document if it matches the system."""
    # List of 'available' documents in the system
    available_docs = ["Lending Criteria", "Pricing Matrix", "Funding Calculator"]
    # The user will be able to see what files are in the system already to reduce the possibility of the user requesting an unavailable file
    for doc in available_docs:
        print(doc)
    requested_doc = input("[Bot]: Which document do you need? ").strip()
    
    # Check if the requested document exists in the system (Case-insensitive)
    if any(doc.lower() == requested_doc.lower() for doc in available_docs):
        print(f"[Bot]: Found! Your '{requested_doc}' is being downloaded now.")
    else:
        print(f"[Bot]: Sorry, I couldn't find '{requested_doc}'. Available: {available_docs}")

# Function 3: Status Query Workflow
def handle_status_query():
    """Returns the status of a specific application."""
    app_id = input("[Bot]: Please enter your Application ID (e.g., ABC001): ").strip().upper()
    
    # Mock data for status lookup
    if app_id == "ABC001":
        print(f"[Bot]: Application {app_id} is currently: 'Under Review'.")
    else:
        print(f"[Bot]: Application {app_id} not found. Please check the ID and try again.")

#----------------------------------Main ChatBot------------------------
def support_bot():
    print("---Now talking with Support Chatbot---")
    query=input("[Bot]: How can I help you?(email, document, status):").lower()
        # Match user input to predefined intents
    if "email" in query:
        handle_email_update()
    elif "document" in query or "file" in query:
        handle_document_request()
    elif "status" in query or "application" in query:
        handle_status_query()
    else:
        print("[Bot]: I'm sorry, I didn't catch that. Connecting you to the Operations team.")



if __name__ == "__main__":

    support_bot()
