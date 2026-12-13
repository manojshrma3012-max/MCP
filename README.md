# Local Expense Tracker MCP Server

A locally hosted **Model Context Protocol (MCP) server** that enables AI assistants to interact with an expense-tracking database through structured tools. It allows an AI client to add, retrieve, and manage expense records using natural language.

The project explores how MCP standardizes communication between AI applications and external tools, allowing LLMs to perform real-world operations through a well-defined interface.

## Features

- **Add Expenses:** Insert new expense records into the database.
- **Fetch Expenses:** Retrieve stored expense records.
- **Database Integration:** Perform database operations through MCP tools.
- **Local Execution:** Runs locally on your machine without requiring a remotely hosted MCP server.
- **AI Tool Integration:** Expose expense-management functionality to compatible MCP clients.
- **Structured Tool Calling:** Define tools with explicit names, descriptions, and input schemas.

## Architecture

```text
          AI Assistant / MCP Client
                     |
                     | MCP Protocol
                     |
              Local MCP Server
                     |
              Registered Tools
              /      |       \
         Add Expense |   Fetch Expenses
                     |
               Database Layer
                     |
              Expense Database
```

## Tech Stack

- Model Context Protocol (MCP)
- [Add your programming language]
- [Add your database]
- [Add your database library/ORM]

## Available MCP Tools

| Tool | Description |
|---|---|
| `add_expense` | Adds a new expense to the database. |
| `fetch_expenses` | Retrieves expense records from the database. |

*More tools can be added as the project evolves.*

## Example Use Cases

Once connected to a compatible MCP client, you can interact with your expense database using natural language.

**Adding an expense:**
> Add ₹250 expense for lunch today under Food.

**Fetching expenses:**
> Show me all my expenses.

**More advanced possibilities:**
> How much did I spend on food this month?

> Show my highest expenses.

> Summarize my spending for this week.

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <PROJECT_DIRECTORY>
```

### 2. Install dependencies

Follow the installation instructions for your chosen language and package manager.

### 3. Configure environment variables

Create a `.env` file and configure your database connection:

```env
DATABASE_URL=your_database_connection_string
```

### 4. Start the MCP server

Run the server using the appropriate command for your implementation.

### 5. Connect an MCP Client

Configure your MCP-compatible client to launch the local server and expose its tools to the AI assistant.

## Learning Objectives

This project is built to explore:

- Understanding the Model Context Protocol.
- Building local MCP servers.
- Defining and registering MCP tools.
- Understanding tool discovery and tool invocation.
- Connecting AI clients with external databases.
- Handling structured inputs and database operations through MCP.

## Future Improvements

- Update and delete expense records.
- Expense categorization.
- Monthly and yearly spending analytics.
- Budget tracking and spending limits.
- Date-based and category-based filtering.
- AI-powered financial summaries.

---

**Built as a hands-on project while learning the Model Context Protocol (MCP).**