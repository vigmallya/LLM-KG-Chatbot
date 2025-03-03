# 🌍 📖 Knowledge Graph Question Answering Chatbot

## Overview

The **KG-QA-Chatbot** project combines a **Language Model** (LLM) with a **Knowledge Graph** (KG) to create a chatbot capable of answering user queries with knowledge extracted from DBpedia. This repository provides the code for building, testing, and running the chatbot, including all necessary steps for setup and usage. The system is designed to fetch data from a knowledge graph, process the information using a pre-trained language model, and provide relevant responses.

![image](assets/'KG_QA_Chatbot'.png)

## Table of Contents

1. [Overview](#overview)
2. [Flow Diagram](#flow-diagram)
3. [Team Members](#team-members)
4. [Project Structure](#project-structure)
5. [Installation Instructions](#installation-instructions)
   1. [Prerequisites](#prerequisites)
   2. [Step 1: Clone the repository](#step-1-clone-the-repository)
   3. [Step 2: Create a virtual environment](#step-2-create-a-virtual-environment)
   4. [Step 3: Install the dependencies](#step-3-install-the-dependencies)
   5. [Step 4: Setup API Key and Base URL](#step-4-setup-api-key-and-base-url)
   6. [Step 5: Run the chatbot](#step-5-run-the-chatbot)
6. [Example Questions for Testing the Model](#example-questions-for-testing-the-model)
   1. [Easy](#easy)
   2. [Moderate](#moderate)
   3. [Challenging](#challenging)


## Flow Diagram

![image](assets/flow_diagram.png)

The flow diagram above illustrates the architecture and the workflow of the KG-QA-Chatbot. It shows how the chatbot processes the input query, fetches relevant data from DBpedia, and generates an appropriate response using a language model.

## Team Members

- **Vignesh Mallya** - 4001498
- **Bhavan Raju** - 4000149
- **Shree Shaangavi N** - 4000243

## Project Structure
```bash
LLM-KG-Chatbot/
├── src/                          # Contains all the source code files for the project
│   ├── __init__.py                # Marks the folder as a Python package (if needed)
│   ├── main.py                    # Main execution script for running the chatbot or app
│   ├── logger.py                  # Contains logging functionality for tracking events and errors
│   ├── prompt_template.py        # Holds templates for generating prompts to the language model
│   ├── prompts.py                 # Defines the actual prompts used in the interaction with the model
│   ├── sparql_handler.py          # Handles querying and interacting with the SPARQL endpoint (for knowledge graph queries)
│   ├── helper.py                  # Includes helper functions used throughout the project
│   └── config.py                  # Configuration file for project settings and variables
├── .streamlit/                    # Folder for Streamlit-specific configurations
│   └── secrets.toml               # Stores sensitive information like API keys and credentials
├── requirements.txt               # Lists the external libraries and dependencies required to run the project
├── README.md                      # Provides an overview of the project, installation instructions, and usage details
```

## Installation Instructions

Follow the steps below to set up the project on your local machine.

### Prerequisites

Before setting up the project, ensure that you have the following installed:
- Python 3.8 or higher
- Git
- pip (Python package manager)

### Step 1: Clone the repository

Clone this repository to your local machine using the following command:

```bash
git clone https://github.com/vigmallya/LLM-KG-Chatbot.git
cd LLM-KG-Chatbot
```

### Step 2: Create a virtual environment

It is recommended to use a virtual environment to manage dependencies. 
Create and activate a virtual environment by running the following commands:

For **Windows**:

```bash
python -m venv venv
.\venv\Scripts\activate
```

For **Linux/Mac**:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install the dependencies

Install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

### Step 4: Setup API Key and Base URL

The chatbot requires an API key and base URL for accessing external services. To add these, go to `secrets.toml` file in the .streamlit directory of the project and include the following:

```toml
[API]
MODEL_API_KEY = = "YOUR_API_KEY"
MODEL_END_POINT = "YOUR_BASE_URL"
```

Ensure to replace `YOUR_API_KEY` and `YOUR_BASE_URL` with your actual API credentials.

### Step 5: Run the chatbot

Once the dependencies are installed and the secrets are configured, you can start the chatbot by running:

```bash
streamlit run src/main.py
```
Open your web browser and navigate to the URL displayed in your terminal (typically http://localhost:8501)
Begin chatting with the KG-QA-Chatbot!

The chatbot will be ready to respond to your queries based on the DBpedia knowledge graph.

## Example Questions for Testing the Model

Here are some example questions you can use to test the chatbot:

### **Easy**  
- What is the currency of Japan?  
- What is the capital city of Brazil?  
- Who painted the Mona Lisa?  
- Who wrote Romeo and Juliet?  


### **Moderate**  
- Where was Narendra Modi born? / Where was Albert Einstein born?  
- How tall is the Eiffel Tower in meters?
- Who directed the movie "The Matrix"?  
- What is the maximum depth of the Pacific Ocean in meters?
- How old was Albert Einstein when he died?


### **Challenging**  
- How many official languages does Singapore have? /  How many official languages does Switzerland have?
- What is the route end of the Birmingham and Oxford Junction Railway?  
- Where can one find Dzogchen Ponlop Rinpoche?  
- Which car brand has manufactured the most models?  

These queries will be processed by the chatbot, and it will return the relevant information fetched from DBpedia.

## Acknowledgments
**Educational Resources**:
  - [Idea for Flow of the Chatbot](https://www.youtube.com/watch?v=KMXQ4SVLwmo&list=PLqcuyyFUacMjCDvXrIf5E_FQQ5l7ES8xI&index=16)
  - [Setting up UI](https://www.youtube.com/watch?v=sBhK-2K9bUc&list=PLqcuyyFUacMjCDvXrIf5E_FQQ5l7ES8xI&index=18)

## Contribution Guidelines

Feel free to contribute to this project. To make contributions, follow these steps:

1. Fork this repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to the feature branch.
5. Open a pull request describing the changes.

## License

This project is open-source and available under the MIT License.
