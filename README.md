# Shubhangi's Rule-Based Chatbot

**CodSoft AI Internship — Task 1**

## 1. Project overview
This is a beginner-friendly, rule-based chatbot written in Python. It accepts a message from the user, checks it against predefined rules, and returns an appropriate response.

## 2. Objectives
- Understand basic chatbot conversation flow.
- Accept user input.
- Match messages using conditional statements.
- Provide appropriate responses and a graceful exit.

## 3. Technologies
- Python 3
- Built-in Python functions: `input()`, `print()`, `strip()`, and `lower()`
- Conditional statements (`if`, `elif`, `else`)
- A `while` loop

No external libraries are required.

## 4. How to run
1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

   ```bash
   python chatbot.py
   ```

   On some systems, use `python3 chatbot.py`.

## 5. Example conversation

```text
WELCOME TO SHUBHANGI'S CHATBOT
Type 'help' to see what I can do.
Type 'bye' to end the conversation.

You: hello
Bot: Hello! How can I help you today?
You: what is your name
Bot: I'm Shubhangi's Chatbot, a simple rule-based assistant.
You: help
Bot: I can greet you, tell you my name, answer how I am, and end our conversation.
You: bye
Bot: Goodbye! Have a lovely day!
```

## 6. Supported messages

| User message | Chatbot behavior |
|---|---|
| hello / hi / hey | Greeting |
| what is your name / who are you | Introduces itself |
| how are you | Gives a status response |
| help / what can you do | Lists capabilities |
| thanks / thank you | Acknowledges thanks |
| bye / goodbye / exit / quit | Ends the conversation |
| Any other message | Gives a fallback response |

## 7. Testing checklist
- [ ] `hello` returns a greeting.
- [ ] `HI` also returns a greeting (case-insensitive).
- [ ] `help` describes the chatbot's capabilities.
- [ ] An unsupported message returns the fallback response.
- [ ] `bye` ends the conversation.

## 8. Limitations and future improvements
This is a rule-based chatbot, not a generative AI model. It only recognizes the messages listed in its rules. Future improvements could include more patterns, a graphical interface, natural-language processing, or an AI model.

## 9. Internship submission note
Before submitting, run the project on your laptop, capture genuine screenshots of the working program, and record a short demonstration. Review the internship instructions and submission form for any additional requirements.
