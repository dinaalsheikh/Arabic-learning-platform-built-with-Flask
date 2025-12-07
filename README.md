# Arabia - An Arabic Learning Platform

#### Video Demo: https://youtu.be/uLLhdvu659Y

#### Description:

**Arabia** is a simple educational web platform built using the Flask framework in Python. It was developed as a _ - final project for CS50x. The goal of Arabia is to help users learn Arabic by listening to structured audio lectures. The platform allows users to register, log in, browse available courses, and purchase access to locked content.

The project is focused on creating a smooth user experience by splitting the interface into clearly separated pages (login, register, pricing, etc.) and using Flask's templating system (`Jinja2`) to manage layout inheritance. The backend logic is fully implemented using Flask, and user data is stored in a lightweight SQLite database.

---

## 💻 How It Works:

- A new user can register using the `register.html` page.
- Once registered, the user is automatically logged in and can view available Arabic courses.
- Some courses are locked. These are displayed with a blur effect and a lock button.
- When a user clicks the lock button, they are redirected to the `pricing.html` page, where they can "simulate" purchasing the course.
- After purchase, the database updates the user’s status, allowing access to full course content.
- Audio lectures are embedded using the HTML5 `<audio>` tag, so users can listen without downloading.

---

## 🗂️ Files and Directories

- `app.py`: The main Flask application file containing all route logic and session management.
- `students.db`: The SQLite database file, containing a table `student` with columns for id, name, hashed password, age, and purchase status.
- `templates/`: HTML files:
  - `layout.html`: Base layout template
  - `index.html`: Homepage
  - `login.html`: Login page
  - `register.html`: Registration form
  - `pricing.html`: Payment simulation page
  - `courses.html`: Shows locked courses
  - `my_courses.html`: Shows unlocked (purchased) courses
  - Other course-specific pages: `grammar.html`, `alpha.html`, `listen.html`
- `static/`: Static assets:
  - `audio/`: Folder containing audio lecture files
  - `images/`: Folder for images (backgrounds, icons)
  - CSS files (e.g., `login.css`, `register.css`, etc.), each file is dedicated to styling one specific page

---

## ⚙️ Technologies Used

- **Python 3** and **Flask** for backend development
- **SQLite** as a lightweight local database
- **HTML5/CSS3** for structure and styling
- **Bootstrap 5** for layout and responsive design
- **Jinja2** for dynamic HTML rendering
- **HTML5 `<audio>` tag** for audio playback
- **Flask Session** for managing user sessions

---

## 🧠 Design Decisions

- Each HTML page has a matching CSS file for better code organization and maintainability.
- Session management uses `Flask-Session` to persist user state across pages.
- Courses are protected visually with blur overlays instead of full authentication control (for demo purposes).
- Passwords are stored securely using hashing (`werkzeug.security`).
- After login or registration, users are directly shown the `courses.html` page.

---

## 🚀 How to Run the Project Locally

### Requirements:
- Python 3
- Flask (`pip install flask`)
- Flask-Session (`pip install flask-session`)

### Steps:
1. Download or clone the repository.
2. Open terminal in the project folder.
3. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate


### Use of ChatGPT:

- I used ChatGPT as a supportive tool during the development of this project, specifically in the following ways:

- to simplify the Bootstrap template code and to help me recall specific syntax and code patterns during development. However, I made sure I fully understood every part of the code and applied the suggestions with a clear understanding of how they work.



- To generate clean and semantic HTML for the audio course display page (my_courses.html), after I described the     layout and user interaction I had in mind.

- To understand new CSS and Flask components, especially when I wanted quick explanations or comparisons between different approaches.

- All backend logic, routing (Flask routes), session management, database integration (students.db), and the project structure were entirely written by me. ChatGPT was only used for clarification and optional code suggestions, all of which I reviewed, understood, and customized for my needs.

## 🔒 Limitations and Future Ideas

- Course purchase is currently simulated. In the future, it can be connected to real payment gateways like PayPal or Stripe.
- There is no progress tracking for users yet. A feature to monitor lesson completion can be added later.
- The platform currently supports only audio content. In future updates, video lessons or interactive quizzes could be included to enrich the learning experience.



## 📚 Learning Outcomes

This project was developed as the final assignment for CS50x. It provided a valuable opportunity to explore and apply the following concepts:

- Building web applications using **Flask** and the **Jinja2** templating engine

- Managing **static files** such as CSS, audio, and images in a structured Flask project

- Using **SQLite** to store and retrieve data through SQL queries

- Implementing **user sessions** and simple **access control** to protect course content

- Applying both custom CSS and **Bootstrap 5** to create a clean, responsive user interface

 - All styling and structure were created from scratch or extended from Bootstrap templates, with the primary goal of understanding how to integrate front-end and back-end technologies in a practical web application.
