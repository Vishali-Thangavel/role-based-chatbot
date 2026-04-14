# 🤖 Role-Based Chatbot using Python & Ollama

## 📌 Project Overview

This project is a simple **role-based chatbot** built using Python and Ollama.
It allows users to interact with an AI model in different roles such as a Python Tutor, Fitness Coach, and Travel Guide.

The chatbot changes its response style based on the selected role using system prompts.

---

## 🚀 Features

* 🔹 Multiple roles (Python Tutor, Fitness Coach, Travel Guide)
* 🔹 Dynamic AI responses based on role
* 🔹 Conversation memory
* 🔹 Option to switch roles during chat
* 🔹 Simple command-line interface

---

## 🛠️ Technologies Used

* Python
* Ollama (LLM)
* Command Prompt / VS Code

---

## 📂 Project Structure

```
project/
│── chat.py
│── README.md
```

---

## ▶️ How to Run

### Step 1: Install Ollama

Download and install Ollama from the official website.

### Step 2: Pull Model

```
ollama pull llama3.2:3b
```

### Step 3: Install Python Package

```
pip install ollama
```

### Step 4: Run the Program

```
python chat.py
```

---

## 🎮 Usage

1. Select a role:

   * Python Tutor 👨‍🏫
   * Fitness Coach 💪
   * Travel Guide 🌍

2. Start chatting with the AI

3. Use commands:

```
switch  → Change role
quit    → Exit chatbot
```

---

## 📸 Sample Output

```
=== Role-Based Chat ===
Available Roles:
1. Python Tutor
2. Fitness Coach
3. Travel Guide
```

---

## 🎯 Conclusion

This project demonstrates how **prompt engineering** and **role-based interaction** can be used to create dynamic chatbot experiences using large language models.

---

## 👩‍💻 Author

Your Name

---

## ⭐ Acknowledgement

This project is built for learning purposes using Ollama and Python.
