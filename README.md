<div align="center">

# 🔄 BWT Networking Simulator

### Client-Server Architecture for Burrows-Wheeler Transformation

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Networking](https://img.shields.io/badge/Networking-TCP_Sockets-orange?style=for-the-badge)
![Multithreading](https://img.shields.io/badge/Concurrency-Multithreading-red?style=for-the-badge)

</div>

---

## 📖 About The Project

This project implements a distributed system to calculate the **Burrows-Wheeler Transform (BWT)**, a fundamental algorithm introduced in 1994 for data compression (used in tools like `bzip2`).

Instead of just writing the algorithm, I built a **Multithreaded TCP Server** capable of handling multiple concurrent client requests. The server processes raw strings, applies the BWT logic, and returns the rearranged string to the client.

---

## 🧠 How The Algorithm Works

The BWT doesn't compress data by itself; it reorganizes textual data to group similar characters, making it much easier for other compression algorithms to do their job.

The core logic (`logica.py`) follows these exact mathematical steps:

1. Appends an "End of String" character (`$`) to the input.
2. Generates a matrix of all possible cyclic rotations of the string.
3. Sorts all the rotations alphabetically.
4. Extracts the last column of the sorted matrix to form the final transformed string.

**Example execution:** If a client sends `banana`, the server processes it and correctly returns `annb$aa`.

---

## 🏗️ Technical Architecture & Multithreading

The system uses a classic Client-Server model over TCP/IP:

- **`server.py`:** Listens on port `6000`. It utilizes Python's `threading` library to spawn a new, independent thread (`daemon=True`) for every incoming client connection.
- **`client.py`:** Features an interactive CLI with a custom ASCII-art banner. It connects to the server, sends the user's input, and awaits the transformed response.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ installed.

### Execution

**1. Run the Server:**
You must start the server first to listen for incoming connections.

```bash
python server.py
```
