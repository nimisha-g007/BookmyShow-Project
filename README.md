# BookMyShow – Movie and Events Website

## Team Members

| Name | Enrollment ID | Section |
| --- | --- | --- |
| Sourabh Pal | 2502140102 | BTech CSDS |
| Nimisha Goyal | 2502140050 | BTech CSDS |
| Rudraksh Karmakar | 2502140060 | BTech CSDS |
| Harshit Raut | 2502140026 | BTech CSDS |
| Kritika Rawat | 2502140034 | BTech CSDS |

## 1. Project Title

**BookMyShow – Django Movie and Events Website**

BookMyShow is a web-based movie and events discovery platform developed using Django. It is inspired by the layout and functionality of online movie and event ticketing platforms.

This is an academic project and is not affiliated with the official BookMyShow company.

## 2. Project Objective

The objective of this project is to develop a user-friendly website where users can explore movies, discover upcoming events, view detailed information, and create or access their accounts.

The project demonstrates the implementation of Django, database management, user authentication, dynamic web pages, HTML templates, and CSS styling.

## 3. Features

### Home Page
- Navigation bar with links to different sections.
- Recommended Movies section.
- Movie posters and details.
- Premieres section.
- Live Events section.
- Responsive and visually appealing layout.

### Movies Page
- Displays available movies dynamically from the database.
- Shows movie posters and information.
- Allows users to open individual movie detail pages.

### Movie Detail Page
- Displays detailed information about a selected movie.
- Shows movie title, genre, language, duration, rating, release date, and description.

### Demo Movie Booking
- Choose an upcoming cinema showtime and select available seats.
- Review the total and confirm a reservation.
- View a confirmation in the same browser session.

### Events Page
- Displays available events dynamically from the database.
- Shows event images, categories, locations, dates, and prices.
- Allows users to open individual event detail pages.

### Event Detail Page
- Displays detailed information about a selected event.
- Includes event title, category, city, venue, date, price, and description.

### About Page
- Provides information about the BookMyShow project.

### Login Page
- Allows registered users to log in.
- Uses Django authentication.

### Sign Up Page
- Allows new users to create an account.
- Uses Django's built-in user authentication system.

### Logout
- Allows logged-in users to securely log out.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Web page structure |
| CSS | Styling and layout |
| SQLite3 | Database management |
| Django Authentication | Login and registration |
| Git and GitHub | Version control and project hosting |

## 5. Project Structure

```text
BookmyShow-Project/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── website/
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   │       ├── add_sample_data.py
│   │       └── add_demo_showtimes.py
│   ├── static/
│   │   └── website/
│   │       └── css/
│   │           └── style.css
│   ├── templates/
│   │   └── website/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── movies.html
│   │       ├── movie_detail.html
│   │       ├── events.html
│   │       ├── event_detail.html
│   │       ├── about.html
│   │       ├── login.html
│   │       └── signup.html
│   ├── booking.py
│   ├── tests/
│   ├── templatetags/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Installation and Setup Instructions

Follow these steps to run the project on a local computer.

### Step 1: Clone the GitHub Repository

```bash
git clone https://github.com/nimisha-g007/BookmyShow-Project.git
```

### Step 2: Open the Project Folder

```bash
cd BookmyShow-Project
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate the Virtual Environment

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

Generate and export a fresh local development key before running any Django
commands. On macOS or Linux, run:

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

In Windows PowerShell, run:

```powershell
$env:DJANGO_SECRET_KEY = python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

The key is set for the current shell session. Run the setup command again when
you open a new terminal. Keep the key out of Git. Local `.env` files are ignored,
and Django reads the key from the shell environment.

### Step 6: Create the Database and Apply Migrations

```bash
python3 manage.py migrate
```

The project uses SQLite3. The database file (`db.sqlite3`) is created automatically when migrations are applied.

The migration files are included in the GitHub repository, so there is no need to upload the existing local database file.

### Step 7: Add Sample Movies and Events

Run the following command to populate the database with sample records:

```bash
python3 manage.py add_sample_data
```

Alternatively, movies and events can be added through the Django Admin panel.

To add or refresh demo cinema showtimes for the movie booking flow:

```bash
python3 manage.py add_demo_showtimes
```

Use **Book tickets** on a movie detail page to choose a showtime, select seats, review the total, and confirm a demo booking. Showtimes can also be managed through Django Admin. Demo reservations do not process payment or grant admission.

### Step 8: Create an Administrator Account (Optional)

```bash
python3 manage.py createsuperuser
```

Follow the instructions in the terminal to create an administrator account.

### Step 9: Start the Development Server

```bash
python3 manage.py runserver
```

### Step 10: Open the Website

Open the following address in your browser:

http://127.0.0.1:8000/

## 7. Page URLs

The following pages are available after starting the Django development server.

| Page | URL |
|---|---|
| Home | http://127.0.0.1:8000/ |
| Movies | http://127.0.0.1:8000/movies/ |
| Events | http://127.0.0.1:8000/events/ |
| About | http://127.0.0.1:8000/about/ |
| Login | http://127.0.0.1:8000/login/ |
| Sign Up | http://127.0.0.1:8000/signup/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

Individual movie and event detail pages are opened by selecting their respective cards.

## 8. Database and Migrations

The project uses SQLite3 as its database.

The application uses the following models:

**Movie Model**
- Title
- Genre
- Language
- Duration
- Release Date
- Rating
- Poster URL
- Description

**Event Model**
- Title
- Category
- City
- Venue
- Event Date
- Price
- Image URL
- Description

**Showtime, Booking, and BookedSeat Models**
- Showtime stores a movie, cinema, start time, and ticket price.
- Booking stores the reservation reference and total.
- BookedSeat tracks reserved seats and prevents duplicate reservations for a showtime.

Django migration files are included in the `website/migrations/` folder.

The existing `db.sqlite3` file is not included in the GitHub repository. Each user can create their own database by running:

```bash
python3 manage.py migrate
```

To populate the database with sample movies and events:

```bash
python3 manage.py add_sample_data
```

The project uses Django's built-in authentication tables for user registration and login.


Run the booking tests with `python3 manage.py test`.

The screen recording is stored with Git LFS. Install Git LFS before cloning to download the full recording.

## 9. Security and Configuration

- The included settings use a development secret key and enable debug mode. Configure a secure secret key, disable debug mode, and set allowed hosts before deployment.
- The virtual environment is excluded from version control.
- The local SQLite database file is excluded from version control.
- Temporary Python files and local environment files are excluded using `.gitignore`.
- Migration files are included in the repository.
- Each user should create their own local virtual environment and install dependencies using `requirements.txt`.

## 10. Project Limitations

This project includes movie and event discovery, dynamic listings, detail pages, user authentication, and demo movie reservations.

Seat availability is tracked for demo showtimes. The project does not connect to real cinema inventory or process payments.

## 11. GitHub Repository

**Project Repository:**

https://github.com/nimisha-g007/BookmyShow-Project

---

**Project Name:** BookMyShow – Movie and Events Website  
**Framework:** Django  
**Database:** SQLite3  
**Repository:** GitHub
