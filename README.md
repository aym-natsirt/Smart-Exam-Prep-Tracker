# Smart Exam Preparation Tracker

A Python-based desktop application designed to help students organize their subjects, track study progress, monitor topic confidence, and identify areas that need more review.

## Overview

The Smart Exam Preparation Tracker helps students prepare for examinations by providing a simple way to manage subjects and topics, record review sessions, and evaluate their understanding of each topic.

It features a dark-themed graphical user interface built using Python Tkinter.

## Features

- **Dashboard** – Displays an overview of subjects, topics, review sessions, weak topics, and strong topics.
- **Subject and Topic Management** – Add and manage subjects and their corresponding topics.
- **Review Session Logging** – Record study sessions and rate your confidence using a 1–5 star rating system.
- **Progress Monitoring** – Tracks review history and average confidence ratings.
- **Topic Analysis** – Automatically categorizes topics as Weak, Improving, or Strong.
- **Report Generation** – Generates and saves a text report containing study progress and topic analysis.
- **Data Storage** – Saves study information using JSON.

## Technologies Used

- Python
- Tkinter – Graphical User Interface
- JSON – Data Storage
- DateTime – Date and Time Tracking

## Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations)

No additional third-party libraries are required.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/aym-natsirt/Smart-Exam-Prep-Tracker.git
   ```

2. Open the project folder:

   ```bash
   cd Smart-Exam-Prep-Tracker
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Project Structure

```text
Smart-Exam-Prep-Tracker/
│
├── main.py
├── exam_data.json
└── README.md
```

The application uses `exam_prep_data.json` as its active data storage file, which is created automatically when data is saved.

## Purpose

This project was developed as an individual Python programming project to apply programming concepts, graphical user interface development, data handling, and file management in creating a practical student-focused application.

## Author

**Tristan James Bonto**

Bachelor of Science in Computer Science

Batangas State University – Alangilan Campus

---

*Smart Exam Preparation Tracker — Know what you know, fix what you don't.*