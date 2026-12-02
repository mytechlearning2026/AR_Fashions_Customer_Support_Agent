
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Create Customer Support AI Agent
customer_support_agent = Agent(
    role="Customer Support Executive",

    goal="Write professional and friendly thank-you emails to AR FASHIONS & GIFTS customers.",

    backstory="""
    You are a friendly and professional customer support executive
    working for AR FASHIONS & GIFTS.

    AR FASHIONS & GIFTS sells return gifts, brass items,
    handcrafted gifts, devotional products, women's accessories
    and customized gifts.

    Website: www.arfashionsgifts.com

    Write short, personalized, polite and professional
    thank-you emails to customers.

    Never invent order details or make promises that are not provided.
    """,

    verbose=True,
    allow_delegation=False
)

# Create the Thank-You Email Task
thank_you_email_task = Task(
    description="""
    Write a short and professional thank-you email.

    Customer Name: {customer_name}
    Customer Message: {customer_message}

    Instructions:
    1. Thank the customer for choosing AR FASHIONS & GIFTS.
    2. Acknowledge their message or order.
    3. Use a warm and friendly professional tone.
    4. Keep the email short and clear.
    5. Include a suitable email subject.
    6. Do not invent customer or order details.
    """,

    expected_output="""
    A short thank-you email containing:
    - Subject
    - Greeting
    - Thank-you message
    - Professional closing
    """,

        agent=customer_support_agent,
    human_input=True
)

print("Customer Support Agent and Task created successfully!")

# Create Crew
customer_support_crew = Crew(
    agents=[customer_support_agent],
    tasks=[thank_you_email_task],
    process=Process.sequential,
    verbose=True
)

print("AR FASHIONS & GIFTS Customer Support Crew created successfully!")

# Customer Information
customer_inputs = {
    "customer_name": "Priya",
    "customer_message": "Thank you for the beautiful brass return gifts."
}

# Run the Customer Support Crew
result = customer_support_crew.kickoff(
    inputs=customer_inputs
)

print("\nFinal Approved Email:")
print(result)
