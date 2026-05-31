# Maritime Dashboard

An interactive maritime operations dashboard for vessel tracking, port monitoring, geospatial visualization, and maritime situational awareness.

## Overview

Maritime Dashboard is a playground for exploring maritime monitoring and operational intelligence concepts through an interactive map-first experience.

The project focuses on vessel tracking, maritime visualization, operational monitoring, and geospatial analytics. The map serves as the primary interface, allowing users to monitor maritime activities through a modern situational awareness dashboard.

## Features

### Current Features

- Interactive Mapbox-powered maritime map
- 3D map visualization
- Vessel position visualization
- Maritime operations dashboard layout
- Tailwind CSS user interface
- Floating control panels
- Vessel information popup
- Coordinate display
- Navigation and map controls

### Planned Features

- AIS vessel tracking
- Port monitoring
- Maritime zones and geofencing
- Route visualization
- Weather overlays
- Historical playback
- Vessel search and filtering
- Alerts and notifications
- Analytics and reporting
- Asset management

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
│   └── dashboard/
├── core/
├── templates/
│   ├── base.html
│   └── dashboard/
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

- [x] Interactive map
- [x] Tailwind UI
- [x] Mapbox integration
- [x] Vessel markers
- [ ] Vessel details panel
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
