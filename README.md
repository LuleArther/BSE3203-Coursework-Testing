# Software Quality Assurance and Testing - JSONPlaceholder API Case Study

This repository contains automated tests for the JSONPlaceholder API as part of the Software Quality Assurance and Testing (BSE 3203) coursework at Victoria University.

## Project Overview
The project demonstrates the application of software testing principles, including unit, integration, and system testing, using a publicly available REST API (JSONPlaceholder).

## Prerequisites
- Python 3.x
- pip (Python package installer)

## Installation
1. Clone the repository:
   ```bash
   git clone <https://github.com/LuleArther/BSE3203-Coursework-Testing>
   cd <https://github.com/LuleArther/BSE3203-Coursework-Testing>
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests
To execute the automated tests and generate a report, run:
```bash
pytest --html=report.html
```

## Test Cases Covered
- **Post Management:** List posts, create post, update post, delete post.
- **User Management:** List users.
- **Filtering:** Filter posts by userId.
- **Error Handling:** Single post not found (404).

## Author
Lule Arther
Bachelor of Science in Software Engineering
Victoria University
