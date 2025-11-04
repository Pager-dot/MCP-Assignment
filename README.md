# FastMCP File Search with Gemini

This project demonstrates a basic client-server application using the **FastMCP (Model Context Protocol)** framework. The server exposes a tool that searches local files for a given keyword and uses the **Gemini API** to provide an intelligent, AI-generated summary of the findings.

The core idea is to show how to connect **Large Language Models (LLMs)** like Gemini to custom local functionality and data.

## Features

* **File Search Tool:** The server exposes a tool (`search_files_for_keyword`) that scans files in the `./searchable_files` directory.
* **Gemini Summarization:** The search results (snippets of matching text) are passed to the Gemini model, which generates a concise, context-aware summary.
* **Client-Server Architecture:** A `client.py` uses the FastMCP client to call the remote tool exposed by `server.py`.

## Prerequisites

* Python 3.8+
* A **Gemini API Key** (Get one from Google AI Studio).

## 💻 Setup

### 1. Clone the repository and navigate to the directory (Conceptual step)

*(Assuming you have this file structure locally)*

### 2. Install Dependencies

You'll need `fastmcp` and the `google-genai` SDK for the server, along with `python-dotenv`.

```bash
pip install fastmcp google-genai python-dotenv
```

##  Running the Application

You need to run the server and client in two separate terminal windows.

### 1\. Start the Server

In the first terminal, run the FastMCP server:

```bash
python server.py
```


### 2\. Run the Client

In the second terminal, run the client:

```bash
python client.py
```



## 📁 File Structure

```
├── .gitignore -> contains .env file
├── client.py
├── searchable_files
    ├── file1.txt
    └── names.txt
└── server.py
```
