# CMSC 315: Data Structures and Algorithms — Discussion Exercises

Welcome! This repository serves as a centralized archive for my weekly programming discussion posts, implementations, and code experiments throughout **CMSC 315 (Data Structures and Analysis)**.

---

## Repository Structure & Navigation

To keep the project clean and modular, each unit's code and accompanying write-ups are organized into dedicated feature branches rather than cluttering the root directory.

### Quick Branch Directory

| Unit | Topic Focus | Branch Link | Key Concepts / File |
| :--- | :--- | :--- | :--- |
| **Unit 1** | Object-Oriented Programming, Namespaces & Copying | [`unit1`](../../tree/unit1) | `unit1_discussion.py` — Inheritance, class variables, shallow vs. deep copy |
| **Unit 2** | Stacks and Queues | [`unit2`](../../tree/unit2) | `unit2_discussion.py` — LIFO Stack & FIFO Queue implementations with deque |
| **Unit 3** | Recursion & Linked Structures | [`unit3`](../../tree/unit3) | `unit3_discussion.py` - Recursive data parsing & traversal |
| **Unit 4** | Binary Search Trees (BST) | [`unit4`](../../tree/unit4) | `unit4_discussion.py` — Recursive insert, search, in-order traversal & edge cases |
| **Unit 5** | Searching Algorithms (Linear vs. Binary Search) | [`unit5`](../../tree/unit5) | `unit5_discussion.py` — Linear & binary search implementations, $O(n)$ vs $O(\log n)$ performance analysis, dataset size comparison & edge cases |
| **Unit 6** | Hash Tables (Python Dictionaries) | [`unit6`](../../tree/unit6) | `unit6_discussion.py` — Key-value insertion, lookup, update, deletion, collision analysis & missing-key edge cases |
| **Unit 7** | Sorting Algorithms (Bubble Sort vs. Merge Sort) | [`unit7`](../../tree/unit7) | `unit7_discussion.py` — Iterative Bubble Sort & recursive Merge Sort implementations, $O(n^2)$ vs $O(n \log n)$ scalability, multi-dataset comparison & edge cases |
| **Unit 8** | Graphs & Breadth-First Search (BFS) | [`unit8`](../../tree/unit8) | `unit8_discussion.py` — Adjacency list representation, level-by-level BFS traversal with `deque` & `visited` set, dynamic node/edge insertion & edge cases |

---

## Usage & How to View

You can switch between weekly submissions using the branch selector menu at the top left of the repository page, or clone a specific branch locally:

```bash
# Clone the repository
git clone [https://github.com/alexroth323-berry/cmsc315_discussions.git](https://github.com/alexroth323-berry/cmsc315_discussions.git)

# Switch to a specific unit's branch
git checkout unit8