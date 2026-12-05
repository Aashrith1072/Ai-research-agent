# 🤖 AI Research Assistant Agent

## 🚀 What Does This Project Solve & What Is It Used For Exactly?

This project is an **AI Research Assistant**.

**What it solves:** 
Normally, when you want to learn about a new topic, you have to open a web browser, search on Google, click on multiple links, read Wikipedia pages, take your own notes, and summarize everything manually. This takes a lot of time and effort.

**What it is used for exactly:** 
This project acts as your personal automated researcher. You just type a command like, *"Research hammerhead sharks and save the details to a file."* The AI Agent will automatically decide to go to the internet, search DuckDuckGo, read Wikipedia, gather the facts, organize them into a neat summary with its sources, and automatically create a text file on your computer with all the notes. It does the hard work of reading and note-taking for you!

---

## 🛠️ Tech Tools and Programming Languages Used 
*(Explained in the simplest language possible. Note: Complicated terms are explained in brackets).*

### 1. Python (Programming Language)
* **What is it generally used for?** Python is a very popular, easy-to-read programming language used for building websites, analyzing data, and making Artificial Intelligence [smart computer programs].
* **Why am I using it here?** Because it is the easiest language to use when working with AI and has the best tools available for it.
* **What problem does it solve in my project?** It acts as the glue. It is the language that tells the AI brain what to do, when to search the web, and how to save a file.
* **Where else can I use it?** You can use Python to build web games, create automated bots that reply to emails, or analyze math data.

### 2. LangChain (Framework)
* **What is it generally used for?** LangChain is a framework [a toolkit of pre-written code] that makes it extremely easy to build applications powered by AI.
* **Why am I using it here?** Because building an AI agent entirely from scratch takes thousands of lines of code. LangChain gives us pre-built blocks to do it in just a few lines.
* **What problem does it solve in my project?** It easily connects our AI brain to the internet tools (like Wikipedia) and manages the AI's "thought process" so it knows what steps to take.
* **Where else can I use it?** You can use it to build chatbots that read your personal PDF documents and answer questions about them.

### 3. LLMs - Large Language Models (Claude or ChatGPT)
* **What is it generally used for?** An LLM [a super-smart computer brain trained on the entire internet] is used to understand human language, answer questions, and write text.
* **Why am I using it here?** This is the actual "brain" of the project. We need an AI that is smart enough to understand the user's question and decide which tools to use.
* **What problem does it solve in my project?** Without an LLM, the code is just dumb instructions. The LLM gives the project the ability to think, summarize information, and write nicely formatted text.
* **Where else can I use it?** You can use an LLM for anything: translating languages, writing essays, or generating coding solutions.

### 4. Pydantic (Data Validation Tool)
* **What is it generally used for?** Pydantic is a tool that forces data to be organized in a very strict, exact shape.
* **Why am I using it here?** AI models usually spit out messy, plain text. We want the AI to give us the exact same output every time (Topic, Summary, Sources, Tools Used).
* **What problem does it solve in my project?** It forces the AI to output a structured format. Instead of a messy paragraph, Pydantic parses [reads and organizes messy text into neat, usable data] the AI's answer so we can pull out exactly what we need for our code.
* **Where else can I use it?** Whenever you are taking data from users on a website and want to make sure they actually typed a real email address or phone number.

### 5. API Keys (OpenAI / Anthropic)
* **What is it generally used for?** An API Key [a secret password that lets your code talk to another company's computer] is used to get permission to use a service.
* **Why am I using it here?** Because we are borrowing ChatGPT's or Claude's brain. OpenAI and Anthropic require a secret password so they know exactly who is asking their AI questions.
* **What problem does it solve in my project?** It unlocks the door to let our code communicate securely with the world's most powerful AI models.
* **Where else can I use it?** You need API keys to pull live weather data from a weather website or to accept credit cards using services like Stripe.

### 6. Virtual Environment (venv)
* **What is it generally used for?** A Virtual Environment [a separate, safe bubble on your computer just for this project] is used to keep project files isolated.
* **Why am I using it here?** To make sure the downloads for this project do not mess up or conflict with other Python projects on your computer.
* **What problem does it solve in my project?** It keeps our project clean. It ensures that when someone else runs this code, they install the exact right versions of the tools we used.
* **Where else can I use it?** You should use a Virtual Environment for literally every single Python project you ever build!

### 7. DuckDuckGo & Wikipedia Wrappers (Search Tools)
* **What is it generally used for?** These are specific functions that let Python search the DuckDuckGo search engine or read Wikipedia directly through code.
* **Why am I using it here?** So our AI isn't just relying on old information in its brain. We want it to be able to look up live, current facts.
* **What problem does it solve in my project?** It gives the AI "hands and eyes" to go out to the internet, read current events, and pull exact facts instead of making things up.
* **Where else can I use it?** You could build an automated news-fetcher that emails you a Wikipedia summary of a new topic every morning.

---

## 🏗️ How I Built This Project: Start to End

Here is the step-by-step process of how this project was put together.

**Step 1: Folder Setup & Requirements**
* Created a new folder named `AI agent tutorial` and opened it in Visual Studio Code.
* Created a file called `requirements.txt`. This file listed all the packages [pre-written code made by other people that we borrow] needed to build the agent (like LangChain, Pydantic, DuckDuckGo search).
* Created a Virtual Environment using the command line (`python -m venv venv`) to keep the workspace clean, and installed the requirements inside it.

**Step 2: Creating the Core Files**
* Created three files:
  * `main.py` (where the main AI logic lives).
  * `tools.py` (where we give the AI its abilities to search and save).
  * `.env` (a hidden file to store the secret API Keys).

**Step 3: Setting Up the Brain**
* In `main.py`, I imported the AI models. I set up the code to either load OpenAI (ChatGPT) or Anthropic (Claude) using the secret keys from the `.env` file.

**Step 4: Forcing Structured Answers**
* I created a Python class using Pydantic called `ResearchResponse`. I listed out exactly what the AI must give me: a Topic (text), a Summary (text), Sources (a list), and Tools Used (a list).
* I created a "Parser" that takes this strict format and automatically feeds it into the AI's instructions.

**Step 5: Writing the Instructions (Prompt Template)**
* I gave the AI a System Prompt [the core instructions or rules you give to the AI]. I told it: *"You are a research assistant. Answer the user query, use tools, and you MUST provide your output in this specific format."*

**Step 6: Giving the AI "Hands" (The Tools)**
* I moved over to `tools.py` and set up three tools for the AI:
  1. **DuckDuckGo Search:** Allowed the AI to search the general web.
  2. **Wikipedia Wrapper:** Allowed the AI to directly read Wikipedia articles.
  3. **Custom Save Tool:** I wrote a standard Python function that takes text data and saves it to a `.txt` file on the computer. I then wrapped this function in LangChain code so the AI knows it exists.

**Step 7: Creating the Agent and Running It**
* Back in `main.py`, I pulled the tools from `tools.py` into a list.
* I used LangChain's `create_tool_calling_agent` function. I fed it three things: the Brain (LLM), the Instructions (Prompt), and the Hands (Tools).
* I put it all into an `AgentExecutor` which is the actual engine that runs everything.
* Finally, I added an `input()` line so the user can type whatever they want to research. The code runs the AI, the AI does the research using the tools, the code parses the neat output, and prints it clearly on the screen (or saves it to a file if asked)!

---

## 💻 How to Run and Check This Project (In the Simplest Language)

If you want to run this code on your own computer, follow these very simple steps:

### 1. Open the Code
Download or clone this folder to your computer and open it in a code editor like Visual Studio Code.

### 2. Turn on the Virtual Bubble
Open your terminal [the command typing screen at the bottom of the editor]. 

If you are on **Mac/Linux**, type:
```bash
source venv/bin/activate
```
If you are on **Windows**, type:
```bash
./venv/Scripts/activate
```
*(This activates the safe bubble for your project).*

### 3. Install the Tools
In the same terminal, type this command and hit Enter:
```bash
pip install -r requirements.txt
```
*This will download all the necessary coding tools.*

### 4. Add Your Secret Key
Open the `.env` file. You will see blank spots for API keys. Go to the OpenAI or Anthropic website, create a free API key, and paste it into this file. Save the file.

### 5. Run the Project!
In your terminal, type this command and hit Enter:
```bash
python main.py
```
The screen will ask you: *"What can I help you research?"*

Type something like: *"Tell me about the history of computers and save it to a file."*

Press Enter, and watch the AI automatically search the web and create a file for you!