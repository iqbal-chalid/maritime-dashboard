# Maritime Dashboard

An interactive maritime operations dashboard for vessel tracking, route planning, geospatial visualization, and maritime situational awareness.

## Overview

Maritime Dashboard is a playground for exploring maritime monitoring, vessel operations, and route planning concepts through an interactive map-first experience.

The project focuses on vessel tracking, maritime visualization, operational monitoring, route management, and geospatial analytics. The map serves as the primary interface, allowing users to monitor maritime activities and design vessel routes through modern situational awareness tools.

## Features

### Current Features

#### Dashboard

- Interactive Mapbox-powered maritime map
- 3D vessel visualization using GLB models
- Vessel position visualization
- Maritime operations dashboard layout
- Tailwind CSS user interface
- Floating control panels
- Vessel information popup
- Coordinate display
- Navigation and map controls
- Planned and actual route visualization

#### Route Generator

- OpenStreetMap-based route editor
- Route library and route selection
- Route node visualization
- Interactive route editing
- Draggable route nodes
- Live route geometry updates
- Route reset functionality
- Route persistence using database storage
- Reusable route templates
- Named location support

### Planned Features

- AIS vessel tracking
- Port monitoring
- Maritime zones and geofencing
- Weather overlays
- Historical playback
- Vessel search and filtering
- Alerts and notifications
- Analytics and reporting
- Asset management
- Route import and export
- Route playback simulation
- Planned route to actual route conversion

## Dashboard Layout

```text
┌──────────────────────────────────────────────────┐
│                                                  │
│                                                  │
│                Interactive Map                   │
│                                                  │
│                                                  │
│                                                  │
├──────────────────────────────────────────────────┤
│ Floating Controls │ Vessel Information │ Metrics │
└──────────────────────────────────────────────────┘
```

## Project Structure

```text
maritime-dashboard/
├── apps/
│   ├── dashboard/
│   └── route_generator/
├── core/
├── templates/
│   ├── base.html
│   ├── dashboard/
│   │   └── index.html
│   └── route_generator/
│       └── index.html
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── media/
├── .env
├── manage.py
└── requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=your_django_secret_key
MAPBOX_ACCESS_TOKEN=your_mapbox_access_token
```

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/maritime-dashboard.git
cd maritime-dashboard
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Development Server

```bash
python manage.py migrate
python manage.py runserver
```

Open:

```text
http://localhost:8000
```

## Roadmap

### Completed

- [x] Interactive map
- [x] Tailwind UI
- [x] Mapbox integration
- [x] 3D vessel visualization
- [x] Vessel markers
- [x] Route generator module
- [x] Route database models
- [x] Route visualization
- [x] Route node editing
- [x] Route reset workflow
- [x] Route persistence

### Next

- [ ] Route node insertion
- [ ] Route node deletion
- [ ] Named waypoint management
- [ ] Route import/export
- [ ] AIS integration
- [ ] Port management
- [ ] Maritime zones
- [ ] Weather layers
- [ ] Search and filtering
- [ ] Analytics dashboard
- [ ] Alert management
- [ ] Historical playback

## License

MIT License
