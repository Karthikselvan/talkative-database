# Talkative Database / SQL Assistant

**Talkative Database** is a Streamlit-based application that allows users to interact with SQL databases using natural language. Powered by LangChain and OpenAI, it helps you query and visualize data from various sources without writing raw SQL.

## Features

-   **Natural Language Queries**: Ask questions like "List all customers from Germany" or "Which event had the most ticket sales?".
-   **Multi-Database Support**: Comes configured to work with:
    -   `sample_data_dev.tickit` (Redshift/Postgres compatible)
    -   `sqlite` (Northwind sample database)
    -   `bigquery-public-data.samples` (Google BigQuery)
-   **Interactive UI**: Built with Streamlit for a chat-like experience.
-   **Code & Answer Generation**: Displays the generated SQL query alongside the final answer.

## Prerequisites

-   **Python 3.8+**
-   **OpenAI API Key**: You need an API key from OpenAI to power the language model.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd talkative-database
    ```

2.  **Run the setup script:**
    The project includes a `setup.py` script that automatically creates a virtual environment, installs requirements, and sets up local SQLite tables.
    ```bash
    python setup.py
    ```
    *This command will:*
    -   Create a `venv` directory.
    -   Install dependencies from `requirements.txt`.
    -   Initialize the `myDataBase.db` SQLite database with `query/create.sql`.

## Configuration

1.  **Configure the `.env` file**:
    The project includes a `.env` file with placeholder values. Open it and add your actual keys.

2.  **Add your OpenAI API Key:**
    Open the `.env` file and add the following line:
    ```env
    OPENAI_API_KEY=sk-your_api_key_here
    ```

## Usage

1.  **Activate the virtual environment** (if not already active):
    -   Windows: `venv\Scripts\activate`
    -   Mac/Linux: `source venv/bin/activate`

2.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```

3.  **Interact with the Assistant:**
    -   Open your browser (usually `http://localhost:8501`).
    -   Use the chat input to ask questions about your data.

## Project Structure

-   `app.py`: Main entry point for the Streamlit application.
-   `setup.py`: Script for environment setup and database initialization.
-   `query_engine/`: Contains logic for SQL generation and graph processing (LangChain/LangGraph).
-   `data_sources/`: Configuration for different database connections.
-   `query/`: SQL scripts for local database setup.
-   `myDataBase.db`: Local SQLite database (Northwind).
