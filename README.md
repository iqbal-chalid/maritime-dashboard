# Maritime Dashboard

An interactive maritime operations dashboard for vessel tracking, route planning, geospatial visualization, and maritime situational awareness.

## Overview

Maritime Dashboard is a playground for exploring maritime monitoring, vessel operations, route planning, and geospatial analytics through an interactive map-first experience.

The project focuses on vessel tracking, maritime visualization, operational monitoring, route management, and maritime situational awareness. The map serves as the primary interface for both operational monitoring and route design workflows.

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
- Route topology persistence
- Route naming and management
- Route node duplication
- Route node deletion
- Context menu node actions
- Collapsible route management panel
- Collapsible node management panel
- Route node coordinate inspection
- Reusable route templates
- Named location support

## Route Generator Workflow

The Route Generator is designed as a scenario-building tool for maritime demonstrations and simulations.

Users can:

- Select a route from the route library
- Drag route nodes to modify geometry
- Duplicate nodes to extend routes
- Delete nodes from routes
- Save route updates to the database
- Reset routes to their original state
- Manage route nodes through the side panel interface

Generated routes can later be used as:

- Planned routes
- Actual vessel tracks
- Demonstration scenarios
- Playback simulations
- Collision and navigation training examples

## Planned Features

### Route Generator

- Route node insertion at arbitrary positions
- Route sequence management
- Route import from JSON
- Route import from CSV
- Route export to JSON
- Route export to CSV
- Route playback simulation
- Planned route to actual route conversion
- Route timestamps and track generation
- Scenario templates
- Vessel movement simulation

### Dashboard

- AIS vessel tracking
- Port monitoring
- Maritime zones and geofencing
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

## Route Generator Layout

```text
┌──────────────┬──────────────────────┬──────────────┐
│              │                      │              │
│ Route List   │       Map View       │ Route Nodes  │
│              │                      │              │
│              │                      │              │
├──────────────┴──────────────────────┴──────────────┤
│                    Status Bar                      │
└────────────────────────────────────────────────────┘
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
- [x] Planned and actual route visualization
- [x] Route generator module
- [x] Route database models
- [x] Route visualization
- [x] Route node editing
- [x] Route node duplication
- [x] Route node deletion
- [x] Route reset workflow
- [x] Route persistence
- [x] Route topology persistence
- [x] Route management panels
- [x] Collapsible route editor workspace

### Next

- [ ] Route node insertion
- [ ] Route sequence management
- [ ] Route import/export
- [ ] Route timestamps
- [ ] Route playback simulation
- [ ] Planned route to actual route conversion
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
