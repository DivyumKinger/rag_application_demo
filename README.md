# Native RAG Application (Windows Setup Guide)

This repository contains a simple, local Retrieval-Augmented Generation (RAG) application that uses a local vector database and the Gemini API to answer questions based on your documents.

## Prerequisites

Ensure you have Python 3.11+ installed on your system. You can verify this by running:
```cmd
python --version
```

---

## Setup Instructions for Windows

Follow these steps to set up and run the application on your Windows machine:

### 1. Clone or Download the Project
Ensure you are in the project's root directory in your Command Prompt (`cmd`) or PowerShell.

### 2. Create and Activate a Virtual Environment
Create a virtual environment named `.venv` to keep dependencies isolated:

* **Command Prompt (`cmd`):**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate
  ```

* **PowerShell:**
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```
  *(Note: If you get an execution policy error in PowerShell, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` first).*

### 3. Install Dependencies
Install all the required python packages using:
```cmd
pip install -r requirements.txt
```

### 4. Configure Environment Variables
1. Copy the template configuration file to create your `.env` file:
   ```cmd
   copy .env.example .env
   ```
2. Open the new `.env` file in a text editor (e.g., Notepad) and add your Gemini API Key:
   ```env
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### 5. Document Placement
Make sure your PDF document is named **`your-document.pdf`** and is placed in the project root folder.

---

## Running the Application

Once setup is complete, you can query the PDF document in two ways:

### A. Run a Single Question (CLI Mode)
Pass your question directly as an argument:
```cmd
python app.py "What does Chapter 1 cover?"
```

### B. Interactive Mode
Run the script without arguments to start an interactive console session:
```cmd
python app.py
```
* Type your questions and press **Enter**.
* Type **`exit`** or **`quit`** to close the session.

---

## Project Structure
* `app.py`: Main application script.
* `your-document.pdf`: The input document (not private, committed to repository).
* `chroma_db/`: Local database storage directory (auto-generated on first run; ignored by Git).
* `requirements.txt`: Dependencies list.
* `.env`: Private API Key configuration (ignored by Git).
