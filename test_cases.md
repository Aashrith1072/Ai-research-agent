# 🧪 Test Cases and Examples (Terminal Output)

This document shows the exact terminal output you will see when you run the script on your own computer. Because we set `verbose=True` in the code, you get to see the AI's "thought process" and tool usage in real-time.

## Test Case 1: Simple Topic Research

**What this tests:** Can the AI search the internet, read facts, and organize them properly?

**Terminal Execution & Output:**

```bash
$ python main.py
What can I help you research? Tell me about hammerhead sharks.

> Entering new AgentExecutor chain...

Invoking: `wikipedia` with `Hammerhead shark`

Observation: Page: Hammerhead shark
Summary: The hammerhead sharks are a group of sharks that form the family Sphyrnidae, so named for the unusual and distinctive structure of their heads, which are flattened and laterally extended into a "cephalofoil" shape...

Invoking: `search` with `Hammerhead shark fun facts`

Observation: They can see 360 degrees. Their hammer-shaped head allows them to see above and below them at all times. They use electroreceptor organs to find prey hidden in the sand...

--- Final Research Output ---
Topic: Hammerhead Sharks
Summary: Hammerhead sharks belong to the family Sphyrnidae and are known for their unique, flattened, hammer-shaped heads called a "cephalofoil." This distinctive shape gives them 360-degree vision. They also possess electroreceptor organs that help them detect prey, such as stingrays, hiding under the sand.
Sources: ['Wikipedia: Hammerhead shark', 'DuckDuckGo Search']
Tools Used: ['wikipedia', 'search']

> Finished chain.
```

## Test Case 2: Research AND Saving to a File

**What this tests:** Can the AI use multiple tools, such as searching the internet AND creating a real file on your computer?

**Terminal Execution & Output:**

```bash
$ python main.py
What can I help you research? Tell me about the Southeast Asia population and save it to a file.

> Entering new AgentExecutor chain...

Invoking: `wikipedia` with `Demographics of Southeast Asia`

Observation: Page: Southeast Asia
Summary: Southeast Asia is the geographical southeastern subregion of Asia, consisting of the regions that are south of China, south-east of the Indian subcontinent and north-west of Australia... The region has a population of over 675 million, about 8.5% of the world's population...

Invoking: `save_text_to_file` with `{"data": "Topic: Southeast Asia Population\nSummary: The population of Southeast Asia is over 675 million people, making up about 8.5% of the world's population.\nSources: ['Wikipedia: Southeast Asia']"}`

Observation: Saved successfully

--- Final Research Output ---
Topic: Southeast Asia Population
Summary: The population of Southeast Asia is over 675 million people, making up about 8.5% of the world's population. It is a highly diverse region with young populations and rapid economic growth.
Sources: ['Wikipedia: Southeast Asia']
Tools Used: ['wikipedia', 'save_text_to_file']

> Finished chain.
```

**Result on your computer:**
A file named `research_output.txt` appears in your folder containing the saved data!

## Test Case 3: Error Handling

**What this tests:** What happens if the user asks a question that doesn't fit our strict "Research Data" format?

**Terminal Execution & Output:**

```bash
$ python main.py
What can I help you research? just say hello.

> Entering new AgentExecutor chain...

--- Final Research Output ---
Hello! How can I assist you with your research today?

> Finished chain.

Error understanding the AI response: 1 validation error for ResearchResponse
Value error, Expected a dictionary or valid JSON text containing 'topic', 'summary', 'sources', and 'tools_used'. 
```
*(Note: Because we forced the AI to only output strict JSON data using Pydantic, the AI trying to just say "Hello!" causes a Python validation error. This proves our strict formatting rules are working perfectly!)*