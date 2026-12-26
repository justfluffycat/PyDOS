# PyDOS 1.0

**PyDOS** is a simple command-line operating system simulation built with Python. It provides a basic terminal interface with several built-in commands for interacting with the system, displaying the current time, clearing the terminal, printing text, and retrieving data from URLs using `curl`.

## ✨ Features

- **Help** – Display all available commands.
- **Version** – Show the current PyDOS version.
- **Date** – Display the current time.
- **Clear** – Clear the terminal screen.
- **Curl** – Retrieve data from servers using URLs.
- **Echo** – Print text to the terminal.
- **Shutdown** – Exit the PyDOS session.

## 📋 Requirements

Before running PyDOS, make sure you have:

- Python 3.x installed.
- An active internet connection (required for the `curl` command).

PyDOS uses Python's built-in modules, so no additional packages are required.

## 🚀 Installation

1. Clone this repository:
    bash
    
    ```
    git clone https://github.com/justfluffycat/PyDOS.git
    ```
    
2. Navigate to the project directory:
    bash
    
    ```
    cd PyDOS
    ```
    
3. Run PyDOS:
    bash
    
    ```
    python system.py
    ```
    

## 💻 Usage

Once PyDOS starts, you will see the following welcome message:

text

```
Welcome to PyDOS 1.0
type 'help' to see all commands

user@PyDOS:~$
```

Type `help` to display all available commands.

## 📖 Available Commands

|Command|Description|
|---|---|
|`help`|Display all available commands.|
|`ver`|Show the PyDOS version.|
|`date`|Display the current time.|
|`clear`|Clear the terminal screen.|
|`curl (url)`|Retrieve data from a URL.|
|`echo (text)`|Print text to the terminal.|
|`exit`|Exit PyDOS.|
|`shutdown`|Exit PyDOS.|
|`poweroff`|Exit PyDOS.|

## 📝 Command Examples

### Help

text

```
user@PyDOS:~$ help

All Commands
ver         - show version
date        - show date and time
clear       - clear the terminal
curl (url)  - transferring data to and from servers using URLs
echo (text) - display text to the screen
```

### Version

text

```
user@PyDOS:~$ ver
PyDOS Version 1.0
```

### Date

text

```
user@PyDOS:~$ date
19:30:45
```

### Echo

text

```
user@PyDOS:~$ echo Hello World!
Hello World!
```

### Curl

text

```
user@PyDOS:~$ curl example.com
```

Retrieves and displays the response content from the specified URL.

### Clear

text

```
user@PyDOS:~$ clear
```

Clears the terminal screen.

### Exit

text

```
user@PyDOS:~$ exit
```

Terminates the PyDOS session.

## 📁 Project Structure

text

```
PyDOS/
│
├── system.py
├── README.md
├── LICENSE
└── logo.png
```

|File|Description|
|---|---|
|`system.py`|Main PyDOS source code.|
|`README.md`|Project documentation.|
|`LICENSE`|GNU General Public License v2.0.|
|`logo.png`|PyDOS project logo.|

## ⚙️ Built With

- **Python 3** – Main programming language.
- **datetime** – Handles date and time operations.
- **os** – Provides operating system interactions.
- **urllib** – Handles HTTP requests for the `curl` command.

## ⚠️ Notes

- The `curl` command requires an active internet connection.
- URLs without a protocol automatically default to HTTPS.
- HTTP requests have a 10-second timeout.
- PyDOS is a terminal simulation, not a standalone operating system.

## 📜 License

PyDOS is licensed under the **GNU General Public License v2.0 (GPL-2.0)**.

You are free to use, modify, and redistribute this software under the terms and conditions of the GPL-2.0 license.

See the LICENSE file for the full license text.

For more information, visit the [GNU GPL v2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html).

---

**Made with Python 🐍**

_PyDOS 1.0 – A Simple Python-Based Terminal Simulation._
