# Personal Manager Web

A full-featured personal management web application built with **Django 6** and **Tailwind CSS**. Manage your finances, plan trips across Japan, track events, and work shifts — all in one place.

---

## Features

### 💰 Money Dashboard
- Net balance overview with income & expense summary
- Monthly income vs expenses bar chart (last 6 months)
- Spending by category doughnut chart
- Recent transactions with emoji icons per category
- **Savings Goals** — set targets, track progress, add money anytime
- Full transactions list with filters

### ✈️ Trip Planner
- Create and manage trips with destination, dates, and budget
- **Timetable** — day-by-day schedule with start/end times, locations, costs
- **Activities** — checklist of things to do per trip
- **Bookings** — hotels, flights, restaurants with check-in/out dates
- **Places** — key spots with interactive map pins (Leaflet.js + OpenStreetMap)
- **Photos** — members can upload trip photos with captions and view gallery
- **Share trips** — make trips public so others can discover and join
- **Join trips** — browse shared trips in the Discover section
- **Leave trips** — members can leave trips they joined
- Country info via RestCountries API (currency, language, timezone, flag)
- Weather forecast via OpenWeatherMap API

### 📅 Events
- Create and manage upcoming events with date, time, and location
- Mark events as done

### 🗓️ Schedule / Shifts
- Visual calendar for work shifts
- Color-coded shift blocks with labels and notes

### 👤 User Management
- Register, login, logout
- Profile page with password change

### 🎨 UI
- Responsive layout — works on mobile and desktop
- Hamburger sidebar on mobile
- Auto-dismiss alert toasts with icons
- Button loading states on form submit
- Dark-style money dashboard

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 6.0 |
| Database | SQLite (development) |
| Frontend | Tailwind CSS (CDN), Chart.js, Leaflet.js |
| Static files | WhiteNoise |
| APIs | OpenWeatherMap, RestCountries, Nominatim (geocoding) |
| Auth | Django built-in auth |

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/nyinyizaw0908/peronal_manager_web.git
cd peronal_manager_web
```

### 2. Create and activate virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
```bash
# Create a .env file in the project root
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
OPENWEATHER_KEY=your-openweathermap-api-key
```

Get a free OpenWeatherMap API key at [openweathermap.org](https://openweathermap.org)

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create a superuser (optional)
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000`

---

## Project Structure

```
personal_manager_web/
├── core/
│   ├── models.py          # All models (Transaction, Trip, Event, etc.)
│   ├── views.py           # All views
│   ├── forms.py           # All forms
│   ├── urls.py            # URL routing
│   └── migrations/        # Database migrations
├── templates/
│   ├── base.html          # Base layout with sidebar
│   ├── dashboard.html     # Main dashboard
│   ├── money/             # Finance templates
│   ├── trips/             # Trip planner templates
│   ├── events/            # Events templates
│   └── schedule/          # Schedule/shifts templates
├── static/
│   └── css/style.css      # Custom styles
├── personal_manager_web/
│   ├── settings.py        # Django settings
│   └── urls.py            # Root URL config
├── requirements.txt
├── manage.py
└── .env                   # Environment variables (not committed)
```

---

## Models

| Model | Description |
|-------|-------------|
| `Transaction` | Income/expense records with category, amount, date |
| `SavingsGoal` | Savings targets with progress tracking |
| `Event` | Calendar events with date, time, location |
| `Shift` | Work shifts with color coding |
| `Trip` | Trip plans with budget, dates, members |
| `TripActivity` | Checklist activities per trip |
| `TripTimetable` | Time-based schedule items per trip |
| `TripBooking` | Hotel/flight/restaurant bookings |
| `TripPlace` | Places to visit with map coordinates |
| `TripPhoto` | Member-uploaded photos per trip |

---

## Deployment (PythonAnywhere)

1. Upload project files to PythonAnywhere
2. Install requirements: `pip install -r requirements.txt --user`
3. Run: `python manage.py collectstatic --noinput`
4. Run: `python manage.py migrate`
5. Create Web App → Manual configuration → Python 3.13
6. Edit WSGI file to point to your project
7. Set static files path: `/static/` → `~/personal_manager_web/staticfiles`
8. Reload the web app

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DJANGO_SECRET_KEY` | Django secret key | Insecure default (dev only) |
| `DJANGO_DEBUG` | Debug mode | `True` |
| `OPENWEATHER_KEY` | OpenWeatherMap API key | Empty (weather disabled) |

---

## Screenshots

> Trip planner with timetable, places map, photo gallery, weather forecast, and country info.
> Money dashboard with charts, savings goals, and recent transactions.

---

## License

MIT License — feel free to use and modify.

---

Built with Django + Tailwind CSS
