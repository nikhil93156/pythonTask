This project contains a Python script (`fetch_users.py`) that addresses the requirements of the RightChoice.AI intern task, including all core and optional bonus features.

## 🎯 Task Goal

The script performs the following actions:
1.  Uses the `requests` library to fetch user data from the public API endpoint: `https://jsonplaceholder.typicode.com/users`.
2.  Implements **robust error handling** for connection issues, HTTP errors (4xx/5xx), JSON decoding failures, and empty data lists.
3.  Presents the output in two distinct, easy-to-read sections:
    * **Part 1: Display ALL Users** (Core Requirement)
    * **Part 2: Display Filtered Users** (Bonus Requirement)

## 🛠️ Prerequisites

* **Python 3** (The script is compatible with Python 3.6+)
* The **`requests`** library.

### Installation

The script requires the `requests` library to make HTTP calls. Install it using pip:

```bash
pip install requests
