
 🛑 SafeSphere

AI-Powered Real-Time Emergency Detection & Incident Logging System



 📌 Overview

SafeSphere is an AI-powered safety monitoring platform designed to detect potential emergency situations using voice input and automatically log incident data with real-time location tracking.

The system combines voice recognition, keyword-based emergency detection, GPS location capture, and structured incident logging to create a proactive safety solution.

SafeSphere aims to reduce response time during critical situations by minimizing the need for manual interaction.



 🚀 Problem Statement

In emergency situations, individuals may:

* Be unable to unlock their phone
* Be too panicked to make a call
* Lack quick access to emergency contacts
* Fail to document incidents properly

Traditional safety apps often require manual interaction, which may not be possible during high-stress moments.

SafeSphere addresses this by enabling voice-triggered emergency detection and automated incident logging.



✨ Key Features

* Voice-based monitoring system
* Emergency keyword detection (e.g., “help”, “danger”, “stop”)
* Real-time GPS location capture
* Automatic alert triggering
* Incident logging with timestamp
* Safety history dashboard
* Structured database storage (SQLite)



 🧠 How It Works

1. The user activates monitoring mode.
2. The browser captures voice input using speech recognition.
3. The spoken text is sent to the backend server.
4. The system checks for predefined emergency keywords.
5. If detected:

   * An alert is triggered
   * Location coordinates are captured
   * Timestamp is recorded
   * Incident is stored in the database
6. All activity is logged and can be viewed in the history dashboard.



 🗄 Database Design

SafeSphere uses a structured SQLite database to store:

* Spoken text input
* Alert status (SAFE / ALERT)
* Latitude and Longitude
* Timestamp

This enables:

* Incident history tracking
* Data analysis for pattern detection
* Evidence logging
* Future integration with law enforcement systems



 🛠 Tech Stack

Backend

* Python
* Flask

Frontend

* HTML
* CSS
* JavaScript

AI Component

* Keyword-based emergency detection logic
* Browser Speech Recognition API

Database

* SQLite



🌍 Real-World Impact

SafeSphere can be adapted for:

* College campus safety systems
* Women’s safety applications
* Senior citizen emergency monitoring
* Public transport safety
* Workplace security systems

The system has potential for integration with SMS gateways, wearable devices, and institutional safety dashboards.
