# AR FASHIONS & GIFTS – Customer Support AI Agent

## Project Overview

This project is a simple AI-powered Customer Support Agent developed using **CrewAI and OpenAI**.

The agent generates short, professional and personalized thank-you emails for customers of AR FASHIONS & GIFTS.

It also implements **Human-in-the-Loop (HITL)** using `human_input=True`, allowing a human to review the generated email and provide feedback before the task is finalized.

## Project Objective

To build a CrewAI agent that:
- Generates professional thank-you emails.
- Understands customer messages.
- Creates personalized email content.
- Accepts human feedback and improves the generated email.

## Technology Stack

- Python
- CrewAI
- OpenAI API
- python-dotenv
- Visual Studio Code

## Project Structure

```text
AR_Fashions_Customer_Support_Agent/
│
├── venv/
├── .env
├── customer_support_agent.py
├── .gitignore
└── README.md
```

## Key Components

### 1. Agent
Created a Customer Support Executive agent with a defined role, goal and backstory.

### 2. Task
Assigned the agent a task to generate short and professional thank-you emails using customer information.

### 3. Crew
Connected the agent and task using CrewAI.

### 4. Human-in-the-Loop
Implemented `human_input=True` to enable human review and feedback.

### 5. Crew Execution
Used `kickoff()` to execute the CrewAI workflow.

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd AR_Fashions_Customer_Support_Agent
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows:

```bash
.\venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install crewai openai python-dotenv
```

### Step 6: Configure API Key

Create a `.env` file in the project folder.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

**Note:** Never upload your actual API key to GitHub.

### Step 7: Run the application

```bash
python customer_support_agent.py
```

## Sample Input

**Customer Name:** Priya

**Customer Message:** Thank you for the beautiful brass return gifts.

## Sample Output

**Subject: Thank You, Priya!**

Dear Priya,

Thank you for choosing AR FASHIONS & GIFTS. We're so happy you loved the beautiful brass return gifts, and we truly appreciate your trust in our small business.

Warm regards,

AR FASHIONS & GIFTS

## Human-in-the-Loop Implementation

The project uses:

```python
human_input=True
```

After generating the initial email, the agent requests human feedback.

The human can:
- Review the generated email.
- Suggest improvements.
- Request changes.
- Accept the final output by submitting no further feedback.

## Learning Outcomes

Through this project, I learned:

- Creating AI agents using CrewAI.
- Defining Agent roles, goals and backstories.
- Creating and assigning tasks.
- Connecting agents and tasks using Crew.
- Executing workflows using `kickoff()`.
- Implementing Human-in-the-Loop feedback.

## Conclusion

Successfully developed a CrewAI-based Customer Support AI Agent for AR FASHIONS & GIFTS.
