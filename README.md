<h1 align="center">👁️ EyeTalk — Eye Blink Based Morse Code Communication System</h1>

<p align="center">
  <img src="docs/assets/eyetalk-banner.png" alt="EyeTalk Project Banner" width="100%">
</p>

<p align="center">
  <strong>Communicate through your eyes. Turn blinks into meaningful messages.</strong>
</p>

<p align="center">
  A Django-based assistive communication system that uses webcam-based eye-blink detection and Morse code.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-5.2.5-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/MediaPipe-Face%20Mesh-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="MediaPipe">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#installation">Installation</a> •
  <a href="#api-reference">API Reference</a>
</p>

---
---

## 📌 Overview

**EyeTalk** is an assistive communication project designed around eye-blink interaction.

The application detects eye landmarks through MediaPipe Face Mesh, calculates eye-opening measurements, identifies blink durations and classifies blinks into Morse-related input categories.

The resulting symbols are collected, decoded into characters and displayed as readable messages. Users can listen to their composed messages, save them and manage their communication settings.

The application also includes user, guardian and administrator interfaces, along with a Morse learning module and practice game.

### 🎯 Project Objectives

- Provide an alternative interaction method using eye blinks.
- Convert blink patterns into Morse code symbols.
- Translate Morse code into readable text.
- Allow users to personalize blink detection settings.
- Provide guardian-related access and management workflows.
- Make Morse learning more interactive through tutorials and practice.

## ✨ Features

### 👁️ Eye-Based Communication

- Webcam-based eye tracking.
- Facial landmark detection using MediaPipe Face Mesh.
- Eye Aspect Ratio (EAR) calculation.
- Four-level blink classification.
- Morse dot and dash collection.
- Automatic character decoding.
- Word separation using configured timing.
- Message composition and editing.

### 🔊 Message Assistance

- Text-to-speech using the browser Speech Synthesis API.
- Save composed messages.
- Delete the last character.
- Clear the current message.
- View saved messages through the application interface.

### ⚙️ Personalized Calibration and Settings

- Open-eye measurement collection.
- Short-blink and long-blink duration collection.
- Automatic calculation of blink timing values.
- Configurable blink sensitivity.
- Character and word gap settings.
- Eye-control toggle.
- SOS toggle.
- Facial mouse setting.

### 👨‍👩‍👧 Guardian Management

- Guardian registration and login.
- Guardian approval workflow.
- Child/user access requests.
- Request verification.
- Approved-user access.
- Connected-user settings management.
- Saved-message viewing and deletion.

### 📚 Morse Learning Module

- Morse code learning interface.
- Alphabet and number reference.
- Blink-to-Morse learning.
- Practice examples.
- Interactive learning game.
- Score and high-score tracking.

### 🛠️ Administrator Interface

- Administrator dashboard.
- User management.
- Guardian management.
- Guardian approval and rejection.
- Feedback management.
- Dashboard statistics and charts.

---



## 🧰 Technology Stack

| Technology               | Purpose                                    |
| ------------------------ | ------------------------------------------ |
| Python                   | Backend programming                        |
| Django 5.2.5             | Web framework                              |
| SQLite                   | Relational database                        |
| HTML5                    | Page structure                             |
| CSS3                     | Interface styling                          |
| JavaScript               | Frontend interaction and camera processing |
| MediaPipe Face Mesh      | Facial landmark detection                  |
| MediaPipe Camera Utils   | Webcam frame handling                      |
| Chart.js                 | Dashboard charts                           |
| Browser Speech Synthesis | Text-to-speech                             |

### Technology Architecture

- **Backend:** Django views, models, sessions and JSON responses.
- **Frontend:** Django templates, JavaScript and CSS.
- **Computer vision:** MediaPipe Face Mesh running in the browser.
- **Database:** SQLite through Django ORM.
- **Communication:** HTTP requests using JavaScript Fetch API.
- **Audio:** Browser-native speech synthesis.

---

## 🏗️ Architecture

### High-Level System Architecture

```mermaid
flowchart TD
    A["User"] --> B["EyeTalk Web Interface"]
    B --> C["Webcam Input"]
    C --> D["MediaPipe Face Mesh"]
    D --> E["Eye Landmark Detection"]
    E --> F["EAR Calculation"]
    F --> G["Blink Duration Detection"]
    G --> H["Django Backend API"]
    H --> I["Blink Classification"]
    I --> J["Morse Symbol Processing"]
    J --> K["Morse Decoder"]
    K --> L["Decoded Text"]
    L --> M["Message Interface"]
    M --> N["Speech Synthesis"]
    M --> O["Save Message"]
    O --> P[("SQLite Database")]
```

### Application Layers

| Layer              | Responsibility                                      |
| ------------------ | --------------------------------------------------- |
| Presentation       | Django HTML templates and CSS                       |
| Browser processing | Webcam access, landmark processing and blink timing |
| Application logic  | Django views and Morse processing                   |
| Data layer         | Django models and SQLite                            |
| Communication      | JSON-based HTTP endpoints                           |

### Main Processing Workflow

```mermaid
flowchart TD
    A["Start EyeTalk"] --> B["Request Webcam Access"]
    B --> C["Initialize MediaPipe"]
    C --> D["Detect Facial Landmarks"]
    D --> E["Calculate Eye Aspect Ratio"]
    E --> F{"Eye Closed?"}
    F -- "Yes" --> G["Record Blink Start"]
    G --> H["Detect Eye Opening"]
    H --> I["Calculate Blink Duration"]
    F -- "No" --> D
    I --> J["Send Duration to Django API"]
    J --> K["Classify Blink"]
    K --> L{"Blink Category"}
    L -- "SHORT" --> M["Append Dot"]
    L -- "MEDIUM" --> N["Append Dash"]
    L -- "LONG" --> O["Delete Last Character"]
    L -- "EXTRA" --> P["Clear Message"]
    M --> Q["Morse Decoder"]
    N --> Q
    Q --> R["Display Decoded Text"]
    R --> D
```

---

## 🧠 Eye-Blink Detection and Morse Processing

### 1. Facial Landmark Detection

EyeTalk uses MediaPipe Face Mesh to obtain facial landmarks from webcam frames.

The implementation uses six landmark points for each eye.

```javascript
const LEFT_EYE = [33, 160, 158, 133, 153, 144];

const RIGHT_EYE = [263, 387, 385, 362, 380, 373];
```

### 2. Eye Aspect Ratio (EAR)

The Eye Aspect Ratio estimates whether the eye is open or closed.

[
EAR = \frac{d(P_2,P_6)+d(P_3,P_5)}
{2d(P_1,P_4)}
]

The application calculates the EAR for both eyes and uses their average.

A value below the configured threshold indicates a closed-eye state.

### 3. Blink Duration Classification

The JavaScript frontend measures blink duration and sends it to Django.

The backend classifies the duration using the user's stored settings.

| Blink category | Application behavior               |
| -------------- | ---------------------------------- |
| SHORT          | Adds a Morse dot (`.`)             |
| MEDIUM         | Adds a Morse dash (`-`)            |
| LONG           | Deletes the last decoded character |
| EXTRA          | Clears the current message         |

Very short durations are ignored as noise.

The actual timing thresholds are configurable and can be personalized through calibration.

### 4. Morse Code Decoding

The Morse engine maintains alphabet and number mappings.

Example:

| Character | Morse code |
| --------- | ---------- |
| A         | `.-`       |
| B         | `-...`     |
| C         | `-.-.`     |
| E         | `.`        |
| S         | `...`      |
| O         | `---`      |
| 1         | `.----`    |
| 2         | `..---`    |
| 3         | `...--`    |

Example message:

```text
Morse: .... . .-.. .-.. ---
Text:  HELLO
```

Spaces between words are represented using `/` in the Morse encoding.

---

## 🧩 Application Modules

### 1. User Module

Responsible for user registration, login, profile management, communication and personalized settings.

### 2. EyeTalk Communication Module

Responsible for:

- Webcam initialization.
- Eye landmark detection.
- Blink-duration measurement.
- Backend blink classification.
- Morse symbol collection.
- Character decoding.
- Message composition and saving.

### 3. Calibration Module

The calibration process contains three phases:

1. **Open-eye measurement:** Collects eye measurements while the user keeps their eyes open.
2. **Short-blink measurement:** Collects five natural blink durations.
3. **Long-blink measurement:** Collects three held-blink durations.

The application calculates personalized timing values and submits them to the settings API.

### 4. Guardian Module

Provides guardian registration, approval and user-access workflows.

Access to a user's settings and saved messages is checked against approved guardian access requests in the relevant views.

### 5. Administrator Module

Provides administrative pages for managing users, guardians, requests and feedback.

### 6. Learning Module

Provides Morse code reference material and practice activities.

### 7. Game Module

Generates practice letters, accepts blink-based Morse input and stores a user's high score.

---

## 🗄️ Database Design

EyeTalk uses Django ORM with SQLite in the supplied project configuration.

### Main Models

| Model                   | Purpose                                              |
| ----------------------- | ---------------------------------------------------- |
| `Register`              | User account and profile information                 |
| `guardian_register`     | Guardian account information                         |
| `GuardianAccessRequest` | Guardian-to-user access requests and approval status |
| `UserSettings`          | Personalized blink and interface settings            |
| `Message`               | Saved communication messages                         |
| `GameHighScore`         | User's highest game score                            |
| `Feedback`              | Submitted feedback                                   |
| `PasswordResetOTP`      | Password-reset verification records                  |

### Entity Relationship Diagram

```mermaid
erDiagram
    Register ||--|| UserSettings : has
    Register ||--o{ Message : saves
    Register ||--|| GameHighScore : earns
    Register ||--o{ GuardianAccessRequest : receives
    guardian_register ||--o{ GuardianAccessRequest : submits
    Register o|--o{ PasswordResetOTP : resets
    guardian_register o|--o{ PasswordResetOTP : resets

    Register {
        int id PK
        string username
        string fullname
        string email
        int age
        string address
        string phone
        string health_condition
    }

    guardian_register {
        int id PK
        string fullname
        string email
        string status
    }

    GuardianAccessRequest {
        int id PK
        int guardian_id FK
        int user_id FK
        string relation
        string reason
        string status
    }

    UserSettings {
        int id PK
        int user_id FK
        int short_blink_time
        int medium_blink_time
        int long_blink_time
        int extra_long_blink_time
        float blink_sensitivity
        int pause_time
        int word_gap_time
        boolean enable_eye
        boolean enable_sos
        boolean facial_mouse
    }

    Message {
        int id PK
        int user_id FK
        text text
        json device_info
        datetime created_at
    }

    GameHighScore {
        int id PK
        int user_id FK
        int high_score
    }

    Feedback {
        int id PK
        string username
        string email
        text message
        datetime created_at
    }

    PasswordResetOTP {
        int id PK
        int user_id FK
        int guardian_id FK
        string otp
        datetime created_at
    }
```

*The diagram describes the principal model relationships. It is not a substitute for the complete Django migration history.*

---

## 📁 Project Structure

The following structure is based on the supplied project archive.

```text
morsecode_reader/
│
├── manage.py
├── db.sqlite3
│
├── morsecode_reader/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── morsecode_reader_app/
│   │
│   ├── migrations/
│   │   └── 0001_initial.py
│   │       ...
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   ├── images/
│   │   └── mediapipe/
│   │
│   ├── templates/
│   │   ├── home.html
│   │   ├── index.html
│   │   ├── login_register.html
│   │   ├── user_dashboard.html
│   │   ├── eyetalk_prog.html
│   │   ├── calibration.html
│   │   ├── user_settings.html
│   │   ├── guardian_home.html
│   │   ├── guardian_dashboard.html
│   │   ├── adminhome.html
│   │   ├── learning_home.html
│   │   └── learning_game.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── eye.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── media/
│   ├── images/
│   └── guardian_proofs/
│
└── docs/
    └── assets/
```

---

## 🚀 Installation

### Prerequisites

- Python version compatible with Django 5.2.
- pip.
- Git.
- A webcam.
- A modern browser with webcam support.
- Internet access for the externally loaded MediaPipe and other CDN resources.

### 1. Clone the repository

```bash
git clone https://github.com/Shanidtech/EyeTalk-Morse-Code-System.git

cd EyeTalk-Morse-Code-System
```

### 2. Create a virtual environment

**Windows**

```powershell
python -m venv venv

venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install requirements

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure the project

Before running the application:

- Configure a new Django secret key through environment variables.
- Move email credentials out of source code.
- Configure email settings if email-based features are required.
- Set `DEBUG` appropriately.
- Configure `ALLOWED_HOSTS`.
- Use a fresh development database if you do not intend to use the supplied database.

### 5. Apply database migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

### 6. Create a Django administrator account

```bash
python manage.py createsuperuser
```

This creates a Django admin-site account. It is separate from the application's custom administrator login workflow.

### 7. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

### 8. Allow webcam access

Open the application in a browser that supports webcam access.

Webcam access generally requires `localhost` or a secure HTTPS origin. Grant camera permission when prompted.

---

## 🔌 API Reference

The following routes are defined in the supplied Django URL configuration.

### Blink and Morse APIs

| Method | Endpoint             | Purpose                               |
| ------ | -------------------- | ------------------------------------- |
| POST   | `/api/blink/`        | Classifies a submitted blink duration |
| POST   | `/api/decode-morse/` | Decodes a Morse symbol sequence       |
| POST   | `/eyetalk/save/`     | Saves a composed message              |

### Settings APIs

| Method | Endpoint               | Purpose                                 |
| ------ | ---------------------- | --------------------------------------- |
| GET    | `/api/get-settings/`   | Retrieves the logged-in user's settings |
| POST   | `/api/save-settings/`  | Saves personalized settings             |
| POST   | `/api/reset-settings/` | Restores default settings               |

### Guardian Settings APIs

| Method | Endpoint                                 | Purpose                               |
| ------ | ---------------------------------------- | ------------------------------------- |
| GET    | `/guardian/api/get-settings/<user_id>/`  | Retrieves an approved user's settings |
| POST   | `/guardian/api/save-settings/<user_id>/` | Saves an approved user's settings     |

### Game and Emergency APIs

| Method | Endpoint                | Purpose                              |
| ------ | ----------------------- | ------------------------------------ |
| POST   | `/api/save-game-score/` | Updates a user's high score          |
| POST   | `/trigger_sos/`         | Attempts to email approved guardians |

### Example: Blink Classification

**Request**

```http
POST /api/blink/
Content-Type: application/json
```

```json
{
  "duration": 250
}
```

**Example response**

```json
{
  "blink": "SHORT"
}
```

The result depends on the user's stored blink thresholds.

### Example: Morse Decoding

**Request**

```http
POST /api/decode-morse/
Content-Type: application/json
```

```json
{
  "morse": ".-"
}
```

**Response**

```json
{
  "letter": "A"
}
```

### Example: Save Settings

**Request**

```http
POST /api/save-settings/
Content-Type: application/json
```

```json
{
  "short": 300,
  "medium": 700,
  "long": 1500,
  "extra": 2000,
  "ear": 0.22,
  "pause": 1700,
  "word_gap": 3000,
  "enable_eye": true,
  "enable_sos": true,
  "facialMouse": false
}
```

**Response**

```json
{
  "status": "ok"
}
```

*Note: These examples describe the current application interfaces, not a separately versioned public REST API. Session requirements and request validation differ between endpoints.*

---

## 🔐 Security and Privacy

EyeTalk handles account information, user profiles, messages and guardian-related information. Security must therefore be treated as an important part of future development.

### Important Security Considerations

The supplied source snapshot contains development security configurations that must be addressed before public or production deployment.

- Replace exposed Django secret-key and SMTP credentials immediately.
- Remove hard-coded credentials from source code and Git history.
- Use environment variables or a secure secrets manager.
- Do not commit local databases or private uploaded files.
- Replace custom plaintext password storage with Django's built-in authentication and password hashing.
- Review endpoints marked `csrf_exempt` and apply appropriate CSRF protection.
- Add request validation, authorization checks and rate limiting.
- Configure HTTPS and secure session-cookie settings.
- Review guardian proof uploads and restrict access to private files.
- Avoid exposing personal information in logs, screenshots or public demonstrations.

**Production status:** The supplied project is a development implementation and should not be treated as production-secure without the above hardening and a full security review.

---

## 🧪 Testing and Quality Assurance

The supplied project includes a Django test module, but it currently contains only the default test-file scaffold.

The following checks are useful when developing the project:

```bash
python manage.py check
```

```bash
python manage.py makemigrations --check
```

```bash
python manage.py test
```

### Recommended Test Coverage

| Area                 | Recommended verification                     |
| -------------------- | -------------------------------------------- |
| Registration         | Valid and invalid registration data          |
| Login                | Correct and incorrect credentials            |
| Blink classification | Boundary values for all blink categories     |
| Morse decoding       | Letters, numbers, spaces and invalid symbols |
| Calibration          | Timing calculation and settings persistence  |
| Guardian access      | Pending, approved and rejected requests      |
| Message management   | Save, view and delete authorization          |
| Game                 | Score updates and high-score persistence     |
| SOS                  | Missing guardian and email delivery failures |

### Manual Camera Testing

- Test under different lighting conditions.
- Test with different webcam resolutions.
- Check landmark stability.
- Verify blink timing consistency.
- Test calibration more than once.
- Check behavior when the face moves outside the camera frame.

---

## 📦 Deployment Guide

A production deployment should include the following stages.

### Application Configuration

- Configure environment-based settings.
- Disable Django debug mode.
- Set allowed hosts.
- Configure a production database.
- Configure email delivery.
- Configure static and media file serving.

### Deployment Checklist

- [ ] Replace development secrets and credentials.
- [ ] Review authentication and password storage.
- [ ] Review CSRF and authorization.
- [ ] Configure HTTPS.
- [ ] Run database migrations.
- [ ] Configure static files.
- [ ] Secure uploaded media.
- [ ] Test webcam access on the deployed HTTPS domain.
- [ ] Test email-based workflows.
- [ ] Back up the database.
- [ ] Perform application and security testing.

The supplied project does not include a verified production deployment configuration. Deployment should be completed and tested separately.

---

## 🛣️ Roadmap

The following items are potential future improvements, not claims about existing functionality.

### Core Application

- [ ] Improve blink detection reliability.
- [ ] Add more robust camera error handling.
- [ ] Improve adaptive calibration.
- [ ] Improve Morse input feedback.
- [ ] Add more communication shortcuts.

### Accessibility

- [ ] Improve keyboard accessibility.
- [ ] Add more interface customization.
- [ ] Improve responsive layouts.
- [ ] Add additional language support.
- [ ] Improve speech output options.

### Engineering

- [ ] Add automated unit and integration tests.
- [ ] Add API documentation.
- [ ] Improve authentication and authorization.
- [ ] Introduce environment-based configuration.
- [ ] Add structured logging.
- [ ] Add production deployment documentation.

---

## 🤝 Contributing

Contributions, suggestions and bug reports are welcome.

### Contribution Workflow

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test the application.
5. Commit your changes.
6. Push your branch.
7. Open a pull request.

```bash
git checkout -b feature/your-feature-name

git add .

git commit -m "Add: your feature description"

git push origin feature/your-feature-name
```

Please avoid committing secrets, database files, private uploads or personal information.

---

## 🐛 Troubleshooting

| Problem                         | Suggested solution                                             |
| ------------------------------- | -------------------------------------------------------------- |
| Camera not opening              | Check browser camera permissions and use localhost or HTTPS    |
| MediaPipe not loading           | Check internet access and CDN availability                     |
| Face landmarks not detected     | Improve lighting and position the face within the camera frame |
| Blink classification inaccurate | Run calibration and review timing settings                     |
| Settings not loading            | Check the Django server and browser network requests           |
| Database errors                 | Run `python manage.py migrate`                                 |
| Static files missing            | Verify Django static-file paths and configuration              |
| SOS email not received          | Check SMTP configuration and approved guardian records         |

---

## 📚 Documentation

Suggested documentation structure for future technical documentation:

```text
docs/
│
├── assets/
│   ├── eyetalk-banner.png
│   ├── landing-page.png
│   ├── user-dashboard.png
│   ├── communication-interface.png
│   ├── calibration.png
│   ├── guardian-dashboard.png
│   ├── learning-module.png
│   └── eyetalk-demo.gif
│
├── architecture/
│   ├── system-architecture.md
│   ├── database-design.md
│   └── workflow.md
│
├── development/
│   ├── installation.md
│   ├── api-reference.md
│   └── testing.md
│
└── deployment/
    └── deployment-guide.md
```

---

## 👨‍💻 Author

**Muhammed Shanid**

Python & Django Developer | Full Stack Developer

\<p>   \<a href="[https://github.com/Shanidtech](https://github.com/Shanidtech)">GitHub\</a> •   \<a href="[https://www.linkedin.com/in/muhammed-shanid-p/](https://www.linkedin.com/in/muhammed-shanid-p/)">LinkedIn\</a> •   \<a href="[https://shanid-portfolio-ecru.vercel.app](https://shanid-portfolio-ecru.vercel.app)">Portfolio\</a> \</p>

---

## 📄 License

No license file was present in the supplied project archive. Add a `LICENSE` file and update this section with the selected license before distributing the project.

---

\<p align="center">
&#x20; \<strong>👁️ EyeTalk — Every blink can tell a story.\</strong>
\</p>

\<p align="center">
&#x20; Built with Python, Django, JavaScript and a vision for accessible communication.
\</p>
