<p align="center">
  <img src="docs/assets/EyeTalk_ Neon Vision Interface.png"
       alt="EyeTalk Official Banner"
       width="100%">
</p>

<p align="center">
  <img src="docs/assets/eyetalk-animated.gif"
       alt="EyeTalk Animated Hero"
       width="85%">
</p>

<h1 align="center">EyeTalk – AI-Powered Assistive Communication System</h1>

<p align="center">
  A Django-based assistive communication platform that translates real-time eye blinks into Morse code and readable text using OpenCV and MediaPipe Face Mesh.
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://www.djangoproject.com/"><img src="https://img.shields.io/badge/Django-4.2.7-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django 4.2.7"></a>
  <a href="https://opencv.org/"><img src="https://img.shields.io/badge/OpenCV-4.8.1.78-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV 4.8.1.78"></a>
  <a href="https://developers.google.com/mediapipe"><img src="https://img.shields.io/badge/MediaPipe-0.10.21-0097A7?style=for-the-badge&logo=google&logoColor=white" alt="MediaPipe 0.10.21"></a>
  <a href="https://www.sqlite.org/"><img src="https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="MIT License"></a>
  <a href="https://github.com/Shanidtech/EyeTalk-Morse-Code-System"><img src="https://img.shields.io/badge/GitHub-EyeTalk--Morse--Code--System-181717?style=for-the-badge&logo=github" alt="GitHub Repository"></a>
</p>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Existing System](#existing-system)
- [Proposed System](#proposed-system)
- [Key Features](#key-features)
- [Modules](#modules)
  - [User Management Module](#user-management-module)
  - [Guardian Management Module](#guardian-management-module)
  - [Admin Management Module](#admin-management-module)
  - [EyeTalk Communication Module](#eyetalk-communication-module)
  - [Learning Module](#learning-module)
  - [Learning Game](#learning-game)
  - [Personalized Settings](#personalized-settings)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Detailed Architecture](#detailed-architecture)
- [Eye-Blink Detection Workflow](#eye-blink-detection-workflow)
- [Morse Code Processing Workflow](#morse-code-processing-workflow)
- [Database Design](#database-design)
- [Entity Relationship Diagram](#entity-relationship-diagram)
- [Project Directory Structure](#project-directory-structure)
- [Installation Prerequisites](#installation-prerequisites)
- [Windows Installation Guide](#windows-installation-guide)
- [Virtual Environment Setup](#virtual-environment-setup)
- [Dependency Installation](#dependency-installation)
- [Environment Configuration](#environment-configuration)
- [Database Migration](#database-migration)
- [Running the Application](#running-the-application)
- [Webcam Permission Setup](#webcam-permission-setup)
- [Testing and Verification](#testing-and-verification)
- [Security Implementation](#security-implementation)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)
- [Developer Information](#developer-information)

---

## Project Overview

**EyeTalk** is a web-based assistive communication system built with **Django**, **OpenCV**, and **MediaPipe Face Mesh**. It enables individuals with severe motor impairments—such as paraplegia, quadriplegia, or hemiplegia—to communicate using intentional eye blinks captured through a standard webcam. Blink durations are measured, classified into Morse code dots (`.`) and dashes (`-`), decoded into readable text, and stored or managed within a role-based platform supporting **Users**, **Guardians**, and **Administrators**.

> **Technical Note:** While titled *EyeTalk – AI-Powered Assistive Communication System*, its core detection pipeline is a **computer-vision-based eye-blink communication system** powered by **MediaPipe Face Mesh** facial landmark tracking and **OpenCV** frame processing, paired with deterministic duration-based Morse code classification.

---

## Problem Statement

Individuals living with severe paralysis or neuromuscular conditions often lose the ability to speak or use standard input devices such as keyboards, mice, or touchscreens. Existing assistive hardware—such as specialized infrared eye-trackers or sip-and-puff switches—can be expensive, difficult to calibrate, and inaccessible to many families. There is a need for an affordable, software-driven communication platform that works with a standard webcam and adapts to each user's blink timing.

---

## Project Objectives

- Provide a hands-free, webcam-based communication interface using eye blinks and Morse code.
- Classify blink durations into configurable Morse signals (`.`, `-`, and command gestures) tailored to individual users.
- Offer an interactive **Learning Module** and **Learning Game** to help users practice Morse code.
- Enable **Guardians** to monitor messages, manage user calibration/settings, and request verified access to user accounts.
- Provide **Administrators** with oversight over user accounts, guardian approvals, and access-request verification.
- Enforce strong application security including password hashing, rate limiting, CSRF protection, and OTP-based password recovery.

---

## Existing System

Traditional assistive communication solutions typically rely on:
- Proprietary hardware eye-trackers with high upfront costs.
- Physical switch interfaces that still require minimal limb or head movement.
- Static communication boards that depend on a caregiver's continuous presence.

---

## Proposed System

EyeTalk replaces specialized hardware with a **browser-and-Django web application** using **MediaPipe Face Mesh** and **OpenCV**:
- Uses a standard webcam—no external sensors required.
- Personalizes blink thresholds (`short_blink_time`, `medium_blink_time`, `long_blink_time`, `extra_long_blink_time`, `blink_sensitivity`, `pause_time`, `word_gap_time`) per user.
- Combines real-time communication, SOS triggering, dashboard navigation via short Morse commands, learning tools, and guardian oversight in one unified system.

---

## Key Features

- **Real-Time Eye-Blink to Morse Code:** Detects blinks via MediaPipe Face Mesh, classifies duration, and decodes Morse sequences into text.
- **4-Level Blink Classification & Noise Protection:** Filters accidental micro-blinks (`< 100 ms`) and classifies valid blinks against user-specific thresholds.
- **Eye-Controlled Dashboard Navigation:** Supports short Morse commands (`.` = `NEXT`, `..` = `PREVIOUS`, `-` = `SELECT`, `--` = `BACK`).
- **SOS Emergency Trigger:** Dedicated `/trigger_sos/` endpoint and toggleable `enable_sos` setting.
- **Learning Module & Learning Game:** Interactive Morse practice and high-score tracking (`GameHighScore`).
- **Guardian & Admin Portals:** Role-based dashboards, guardian approval workflow, proof-document verification, and message management.
- **OTP Password Reset:** 6-digit OTPs stored hashed with 5-minute expiration, attempt limits, and single-use enforcement.

---

## Modules

### User Management Module
- Registration, login, profile viewing, and profile editing (`/register/`, `/login/`, `/profile/`, `/edit_profile/`).
- Captures user details including `health_condition` (`paraplegia`, `quadriplegia`, `hemiplegia`, `partial`, `temporary`, `other`).
- Forgot-password workflow via `/user-forgot-password/` with email OTP verification.

### Guardian Management Module
- Guardian registration, login, dashboard, and profile management (`/guardian_register/`, `/guardian_login/`, `/guardian_dashboard/`, `/guardian_profile/`).
- Requesting access to a user's account (`/guardian/request-access/<user_id>/`) with supporting proof image upload (`GuardianAccessRequest`).
- Viewing and deleting user messages (`/guardian/user-messages/<user_id>/`, `/guardian/delete-message/<message_id>/`).
- Adjusting user blink settings remotely (`/guardian/user-settings/<user_id>/`).

### Admin Management Module
- Dedicated admin authentication (`/admin_login/`, `/adminhome/`, `/admin_logout/`).
- Managing registered users (`/userlist/`, `/deleteuser/<id>/`).
- Approving, rejecting, or deleting guardians (`/guardian_list/`, `/approve_guardian/<id>/`, `/reject_guardian/<id>/`, `/delete_guardian/<id>/`).
- Verifying guardian-to-user access requests and viewing uploaded proof documents (`/admin/guardian-list/`, `/verify-guardian-request/<request_id>/`, `/guardian-proof/<request_id>/`).

### EyeTalk Communication Module
- Live eye-blink communication interface (`/eyetalk_prog/`) and eye keyboard (`/eye_keyboard/`).
- Blink classification API (`/api/blink/`), Morse decoding API (`/api/decode-morse/`), and message persistence (`/eyetalk/save/`).
- Calibration page (`/calibration/`) for tuning blink thresholds.

### Learning Module
- Interactive Morse code learning interface (`/eyetalk_learning/`) using the centralized `MORSE_CODE_DICT` (A–Z, 0–9) in `morsecode_reader_app/eye.py`.

### Learning Game
- Gamified Morse code practice (`/learning_game/`) with score comparison (`compare_morse`) and persistent high-score tracking (`/api/save-game-score/` -> `GameHighScore`).

### Personalized Settings
- Per-user `UserSettings` model auto-created via Django signals/helpers.
- Configurable via `/user_settings/`, `/api/get-settings/`, `/api/save-settings/`, and `/api/reset-settings/`.

---

## Technology Stack

| Layer | Technology | Version / Details |
| :--- | :--- | :--- |
| **Backend Framework** | Django | `4.2.7` |
| **Language** | Python | `3.x` |
| **Computer Vision** | OpenCV (`opencv-python`) | `4.8.1.78` |
| **Facial Landmarks** | MediaPipe (`mediapipe`) | `0.10.21` (Face Mesh) |
| **Numerical Computing** | NumPy (`numpy`) | `1.26.2` |
| **Image Processing** | Pillow (`pillow`) | `10.1.0` |
| **Environment Config** | `python-dotenv` | `1.0.0` |
| **Database** | SQLite | `db.sqlite3` |
| **Frontend** | HTML5, CSS3, JavaScript, Bootstrap | Django Templates + Static Assets |

---

## System Architecture

```mermaid
flowchart TB
    subgraph Users["Actors"]
        U["User (Patient)"]
        G["Guardian"]
        A["Administrator"]
    end

    subgraph Frontend["Web Interface (HTML / CSS / JS / Bootstrap)"]
        UI["Django Templates & Static JS"]
        MP["MediaPipe Face Mesh (face_mesh.js / camera_utils.js)"]
    end

    subgraph Backend["Django Application (morsecode_reader_app)"]
        AUTH["Authentication & Security (security.py)"]
        COMM["EyeTalk Communication & Calibration"]
        MORSE["Morse Engine (eye.py)"]
        LEARN["Learning Module & Game"]
        SETT["Personalized Settings"]
        GUARD["Guardian & Admin Management"]
    end

    DB[("SQLite Database (db.sqlite3)")]

    U --> UI
    U --> MP
    G --> UI
    A --> UI

    MP --> COMM
    UI --> AUTH
    AUTH --> COMM
    AUTH --> LEARN
    AUTH --> SETT
    AUTH --> GUARD

    COMM --> MORSE
    LEARN --> MORSE

    COMM --> DB
    LEARN --> DB
    SETT --> DB
    GUARD --> DB
    AUTH --> DB
```

---

## Detailed Architecture

The project is organized into a Django project package (`morsecode_reader`) and a core application (`morsecode_reader_app`):
- **`morsecode_reader/settings.py`**: Loads environment variables via `python-dotenv`, enforces `DJANGO_SECRET_KEY`, configures `SQLite`, and registers `morsecode_reader_app`.
- **`morsecode_reader_app/eye.py`**: Centralizes `MORSE_CODE_DICT`, `REVERSE_MORSE_DICT`, `encode_morse()`, `decode_morse()`, `compare_morse()`, `DASHBOARD_COMMANDS`, and `classify_blink()`.
- **`morsecode_reader_app/security.py`**: Provides password hashing/upgrading, IP+identifier rate limiting, session-key cycling, role decorators (`user_required`, `guardian_required`, `admin_required`), and image upload validation.
- **`morsecode_reader_app/models.py`**: Defines all 8 database models.
- **`morsecode_reader_app/views.py` & `urls.py`**: Exposes web views and JSON APIs for communication, calibration, settings, learning, game scores, and administration.

---

## Eye-Blink Detection Workflow

```mermaid
flowchart LR
    A["Camera Input (Webcam)"] --> B["Frame Processing (OpenCV / Canvas)"]
    B --> C["Face Landmark Detection (MediaPipe Face Mesh)"]
    C --> D["Eye Tracking (EAR / Landmark Distances)"]
    D --> E["Blink Detection"]
    E --> F["Duration Measurement (ms)"]
    F --> G{"Duration >= 100ms?"}
    G -- "No" --> H["Ignore (Noise Protection)"]
    G -- "Yes" --> I["4-Level Classification (classify_blink)"]
```

---

## Morse Code Processing Workflow

```mermaid
flowchart LR
    A["Blink Signals"] --> B["Morse Symbols (. and -)"]
    B --> C["Letter / Word Gap Timing (pause_time / word_gap_time)"]
    C --> D["Morse Processing (eye.py)"]
    D --> E["Decoding (decode_morse / REVERSE_MORSE_DICT)"]
    E --> F["Readable Text & Saved Messages"]
```

---

## Database Design

The SQLite database (`db.sqlite3`) is managed through Django ORM models in `morsecode_reader_app/models.py`:
- **`Register`**: Stores user accounts, profile metadata, health condition, and hashed passwords.
- **`guardian_register`**: Stores guardian accounts, approval `status` (`pending`, `approved`, `rejected`), and profile metadata.
- **`GuardianAccessRequest`**: Links a `guardian_register` to a `Register` user with relation details, reason, and `proof_image`.
- **`UserSettings`**: One-to-one with `Register`; stores blink timing thresholds, sensitivity, gap timings, and feature toggles (`enable_eye`, `enable_sos`, `facial_mouse`).
- **`Message`**: Foreign key to `Register`; stores decoded communication text and optional `device_info` JSON.
- **`GameHighScore`**: One-to-one with `Register`; stores the user's `high_score`.
- **`PasswordResetOTP`**: Foreign keys to `Register` and `guardian_register`; stores hashed OTPs, `attempts`, `is_used`, and `created_at`.
- **`Feedback`**: Stores user feedback submissions (`username`, `email`, `message`, `created_at`).

---

## Entity Relationship Diagram

```mermaid
erDiagram
    Register ||--|| UserSettings : "has settings"
    Register ||--|| GameHighScore : "has high score"
    Register ||--o{ Message : "sends"
    Register ||--o{ GuardianAccessRequest : "target of"
    guardian_register ||--o{ GuardianAccessRequest : "submits"
    Register ||--o{ PasswordResetOTP : "requests"
    guardian_register ||--o{ PasswordResetOTP : "requests"

    Register {
        int id PK
        string email UK
        string username
        string fullname
        int age
        string gender
        string health_condition
        bool profile_completed
    }

    guardian_register {
        int id PK
        string email UK
        string username
        string fullname
        string status
        bool profile_completed
    }

    GuardianAccessRequest {
        int id PK
        int guardian_id FK
        int user_id FK
        string relation
        string status
        datetime created_at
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
        bool enable_eye
        bool enable_sos
        bool facial_mouse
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

    PasswordResetOTP {
        int id PK
        int user_id FK
        int guardian_id FK
        string otp
        int attempts
        bool is_used
        datetime created_at
    }

    Feedback {
        int id PK
        string username
        string email
        text message
        datetime created_at
    }
```

---

## Project Directory Structure

```text
EyeTalk-Morse-Code-System/
├── docs/
│   └── assets/
│       ├── EyeTalk_ Neon Vision Interface.png
│       └── eyetalk-animated.gif
├── morsecode_reader/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── morsecode_reader_app/
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── mediapipe/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── eye.py
│   ├── models.py
│   ├── security.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .env.example
├── .gitignore
├── db.sqlite3
├── LICENSE
├── manage.py
└── requirements.txt
```

---

## Installation Prerequisites

- **OS:** Windows 10 / 11 (or Linux / macOS)
- **Python:** Python 3.10 – 3.12 recommended
- **Hardware:** Working webcam for live eye-blink detection
- **Browser:** Modern Chromium-based browser (Chrome, Edge) or Firefox with camera permissions

---

## Windows Installation Guide

Clone the repository and navigate into the project directory:

```powershell
git clone https://github.com/Shanidtech/EyeTalk-Morse-Code-System.git
cd EyeTalk-Morse-Code-System
```

---

## Virtual Environment Setup

Create and activate a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

---

## Dependency Installation

Install the pinned dependencies from `requirements.txt`:

```powershell
pip install -r requirements.txt
```

---

## Environment Configuration

Copy `.env.example` to `.env` and configure the required variables:

```powershell
Copy-Item .env.example .env
```

Set at minimum:
- `DJANGO_SECRET_KEY` (required; `settings.py` raises `ImproperlyConfigured` if missing)
- `DJANGO_DEBUG=True` (for local development)
- `DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost`
- `ADMIN_USERNAME` and `ADMIN_PASSWORD`

---

## Database Migration

Apply Django migrations to initialize `db.sqlite3`:

```powershell
python manage.py migrate
```

---

## Running the Application

Start the Django development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

---

## Webcam Permission Setup

1. When opening `/eyetalk_prog/`, `/calibration/`, or `/eye_keyboard/`, your browser will prompt for webcam access.
2. Click **Allow** for `http://127.0.0.1:8000` or `http://localhost:8000`.
3. Ensure no other application is exclusively locking the camera.

---

## Testing and Verification

Run the Django test suite (including `Phase5SecurityTests` and `Phase6OTPSecurityTests` in `morsecode_reader_app/tests.py`):

```powershell
python manage.py test
```

---

## Security Implementation

Implemented in `morsecode_reader_app/security.py` and `morsecode_reader/settings.py`:
- **Password Hashing & Legacy Upgrade:** Uses Django's `make_password` / `check_password` and automatically upgrades legacy plain-text passwords on successful login using constant-time `hmac.compare_digest`.
- **Rate Limiting:** Blocks login/OTP attempts after 5 failed tries (`_MAX_LOGIN_ATTEMPTS = 5`) for 300 seconds (`_LOCKOUT_SECONDS = 300`).
- **Session Fixation Protection:** Cycles session keys on login via `request.session.cycle_key()`.
- **Role-Based Access Control:** Enforced via `@user_required`, `@guardian_required`, and `@admin_required` decorators.
- **CSRF Protection:** `CsrfViewMiddleware` enabled globally and verified by unit tests.
- **Safe File Uploads:** `validate_uploaded_image()` checks file size (2 MB avatars, 5 MB proofs), restricts extensions (`.jpg`, `.jpeg`, `.png`, `.webp`), verifies image integrity with Pillow, and renames files to UUIDs.

---

## Troubleshooting

- **`ImproperlyConfigured: DJANGO_SECRET_KEY environment variable is required.`** — Ensure `.env` exists in the project root and defines `DJANGO_SECRET_KEY`.
- **Webcam not detected:** Verify browser camera permissions and ensure `localhost` or `127.0.0.1` is used.
- **MediaPipe / OpenCV import errors:** Confirm the virtual environment is activated and `pip install -r requirements.txt` completed without errors.

---

## Future Enhancements

- Text-to-speech (TTS) audio output for decoded messages.
- Multi-language Morse and predictive word completion.
- Automated CI workflow for running `python manage.py test` on pull requests.

---

## Contributing

Contributions are welcome! Please fork the repository, create a feature branch, and submit a pull request with clear descriptions and passing tests.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## Acknowledgements

- [Django](https://www.djangoproject.com/)
- [OpenCV](https://opencv.org/)
- [MediaPipe](https://developers.google.com/mediapipe)
- [Bootstrap](https://getbootstrap.com/)

---

## Developer Information

- **Author:** Muhammed Shanid
- **GitHub:** [Shanidtech](https://github.com/Shanidtech)
- **Repository:** [EyeTalk-Morse-Code-System](https://github.com/Shanidtech/EyeTalk-Morse-Code-System)
