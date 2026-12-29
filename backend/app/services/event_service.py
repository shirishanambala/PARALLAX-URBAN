"""
Event and Incident Service for PARALLAX-URBAN
Provides management for events and incidents including festivals, public events, road closures, and accidents
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
from uuid import uuid4

from ..services.weather_service import WeatherService


class EventService:
    """
    Event and incident data service for PARALLAX-URBAN

    This service provides:
    - Event data management (festivals, public events, incidents)
    - Documented historical events from news reports
    - Manual event entry support
    - Event relationship with traffic, parking, and weather
    - Data provenance and verification status
    """

    def __init__(self):
        self.project_root = Path(__file__).parent.parent.parent.parent
        self.events_file = self.project_root / "data" / "processed" / "events" / "events.json"
        self.weather_service = WeatherService()

        # Initialize events storage
        self._initialize_events_storage()

        # Load existing events
        self.events = self._load_events()

    def _initialize_events_storage(self):
        """Initialize events storage directory and file"""
        events_dir = self.project_root / "data" / "processed" / "events"
        events_dir.mkdir(parents=True, exist_ok=True)

        if not self.events_file.exists():
            # Initialize with documented historical events
            initial_events = self._get_documented_events()
            with open(self.events_file, 'w', encoding='utf-8') as f:
                json.dump(initial_events, f, indent=2, ensure_ascii=False)

    def _get_documented_events(self) -> List[Dict]:
        """Get documented historical events from news reports"""
        current_date = datetime.utcnow()
        
        events = [
            {
                "id": "dasara-2026",
                "event_type": "festival",
                "name": "Dasara Sarannavaratri 2026",
                "description": "Nine-night Navaratri festival at Sri Kanaka Durga Temple on Indrakeeladri Hill",
                "location": {
                    "name": "Sri Durga Malleswara Swamy Varla Devasthanam, Indrakeeladri",
                    "latitude": 16.5250,
                    "longitude": 80.6400
                },
                "start_time": "2026-10-11T00:00:00",
                "end_time": "2026-10-20T23:59:59",
                "expected_attendance": "Large (devotees from Andhra Pradesh, Telangana, Tamil Nadu, Karnataka)",
                "affected_roads": ["Pamula Kaluva Junction", "PCR Junction", "Prakasam Statue", "Gadda Bomma Centre"],
                "source": "The Hindu, The Hans India",
                "verification_status": "verified",
                "provenance": "documented_news_report",
                "event_status": "completed",
                "timestamp": "2026-11-18T00:00:00"
            },
            {
                "id": "vijayawada-utsav-2026",
                "event_type": "public_event",
                "name": "Vijayawada Utsav 2.0",
                "description": "10-day cultural festival at MBP Stadium, Punnami Ghat, and other locations across the city",
                "location": {
                    "name": "Makineni Basava Punnaiah (MBP) Stadium, Ajith Singh Nagar",
                    "latitude": 16.5390,
                    "longitude": 80.6450
                },
                "start_time": "2026-10-11T00:00:00",
                "end_time": "2026-10-20T23:59:59",
                "expected_attendance": "Large (city residents and devotees visiting Kanaka Durga temple)",
                "affected_roads": ["Roads near MBP Stadium", "Punnami Ghat access roads"],
                "source": "The Hans India",
                "verification_status": "verified",
                "provenance": "documented_news_report",
                "event_status": "completed",
                "timestamp": "2026-11-18T00:00:00"
            },
            {
                "id": "bhavani-mandala-2026",
                "event_type": "religious",
                "name": "Bhavani Mandala Deeksha Mahotsavam 2026",
                "description": "Spiritual vow ceremony at Sri Durga Malleswara Swamy Varla Devasthanam",
                "location": {
                    "name": "Sri Durga Malleswara Swamy Varla Devasthanam, Indrakeeladri",
                    "latitude": 16.5250,
                    "longitude": 80.6400
                },
                "start_time": "2026-11-20T00:00:00",
                "end_time": "2026-11-24T23:59:59",
                "expected_attendance": "Hundreds of devotees",
                "affected_roads": ["Indrakeeladri access roads"],
                "source": "The Hindu",
                "verification_status": "verified",
                "provenance": "documented_news_report",
                "event_status": "completed",
                "timestamp": "2026-11-18T00:00:00"
            },
            {
                "id": "september-2024-flood",
                "event_type": "emergency",
                "name": "September 2024 Flood Event",
                "description": "Heavy rainfall and flooding caused highway closures and bridge damage",
                "location": {
                    "name": "National Highway 65 (Vijayawada-Hyderabad)",
                    "latitude": 16.5200,
                    "longitude": 80.6200
                },
                "start_time": "2024-08-31T00:00:00",
                "end_time": "2024-09-03T23:59:59",
                "expected_attendance": "N/A (emergency event)",
                "affected_roads": ["NH-65 (Vijayawada-Hyderabad)", "NH (Vijayawada-Khammam)", "NH (Eluru-Vijayawada)"],
                "source": "The Hindu, Times of India, Hindu BusinessLine, NDMA Situation Reports",
                "verification_status": "verified",
                "provenance": "documented_news_report",
                "event_status": "completed",
                "timestamp": "2026-11-18T00:00:00"
            },
            {
                "id": "west-bypass-diversion-2026",
                "event_type": "road_closure",
                "name": "West Bypass Flyover Works Traffic Diversion",
                "description": "Traffic diversion for shifting overhead electrical wires at Pamula Kaluva Junction",
                "location": {
                    "name": "Pamula Kaluva Junction, Vijayawada",
                    "latitude": 16.5300,
                    "longitude": 80.6500
                },
                "start_time": "2026-11-20T10:00:00",
                "end_time": "2026-11-20T17:00:00",
                "expected_attendance": "N/A (road closure)",
                "affected_roads": ["West Bypass", "Alternative routes via Chinna Avutapalli, Ramavarappadu, Varadhi"],
                "source": "Deccan Chronicle",
                "verification_status": "verified",
                "provenance": "documented_news_report",
                "event_status": "completed",
                "timestamp": "2026-11-18T00:00:00"
            }
        ]
        
        return events

    def _load_events(self) -> List[Dict]:
        """Load events from storage"""
        try:
            with open(self.events_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            return self._get_documented_events()

    def _save_events(self):
        """Save events to storage"""
        with open(self.events_file, 'w', encoding='utf-8') as f:
            json.dump(self.events, f, indent=2, ensure_ascii=False)

    def get_events(self) -> Dict:
        """
        Get all events

        Returns:
            All events with metadata
        """
        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "data_type": "events",
            "provenance": "mixed_sources",
            "events": self.events,
            "total_count": len(self.events),
            "categories": {
                "festival": len([e for e in self.events if e["event_type"] == "festival"]),
                "public_event": len([e for e in self.events if e["event_type"] == "public_event"]),
                "religious": len([e for e in self.events if e["event_type"] == "religious"]),
                "emergency": len([e for e in self.events if e["event_type"] == "emergency"]),
                "road_closure": len([e for e in self.events if e["event_type"] == "road_closure"]),
                "manually_entered": len([e for e in self.events if e["provenance"] == "manual_entry"]),
                "hypothetical": len([e for e in self.events if e["provenance"] == "hypothetical"])
            },
            "limitations": [
                "No public event API available for Vijayawada",
                "Events documented from news reports (verified)",
                "Manual event entry supported for research purposes",
                "Hypothetical events supported for scenario analysis (clearly labelled)",
                "Event attendance estimates approximate (from news reports)",
                "Affected roads information where documented"
            ]
        }

    def get_event_by_id(self, event_id: str) -> Dict:
        """
        Get event by ID

        Args:
            event_id: Event identifier

        Returns:
            Event details or error
        """
        event = next((e for e in self.events if e["id"] == event_id), None)

        if not event:
            return {
                "success": False,
                "error": f"Event not found: {event_id}",
                "timestamp": datetime.utcnow().isoformat()
            }

        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "data_type": "event",
            "event": event
        }

    def add_event(self, event_data: Dict) -> Dict:
        """
        Add a new event (manual entry)

        Args:
            event_data: Event data

        Returns:
            Created event or error
        """
        # Validate required fields
        required_fields = ["event_type", "name", "description", "location"]
        for field in required_fields:
            if field not in event_data:
                return {
                    "success": False,
                    "error": f"Missing required field: {field}",
                    "timestamp": datetime.utcnow().isoformat()
                }

        # Validate location
        if "latitude" not in event_data["location"] or "longitude" not in event_data["location"]:
            return {
                "success": False,
                "error": "Location must include latitude and longitude",
                "timestamp": datetime.utcnow().isoformat()
            }

        # Validate coordinates
        try:
            lat = float(event_data["location"]["latitude"])
            lon = float(event_data["location"]["longitude"])
            if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
                return {
                    "success": False,
                    "error": "Invalid geographic coordinates",
                    "timestamp": datetime.utcnow().isoformat()
                }
        except (ValueError, TypeError):
            return {
                "success": False,
                "error": "Invalid coordinate format",
                "timestamp": datetime.utcnow().isoformat()
            }

        # Create event
        new_event = {
            "id": str(uuid4()),
            "event_type": event_data["event_type"],
            "name": event_data["name"],
            "description": event_data["description"],
            "location": {
                "name": event_data["location"].get("name", "Unknown location"),
                "latitude": lat,
                "longitude": lon
            },
            "start_time": event_data.get("start_time", datetime.utcnow().isoformat()),
            "end_time": event_data.get("end_time", None),
            "expected_attendance": event_data.get("expected_attendance", None),
            "affected_roads": event_data.get("affected_roads", []),
            "source": "Manual entry",
            "verification_status": event_data.get("verification_status", "unverified"),
            "provenance": event_data.get("provenance", "manual_entry"),
            "event_status": event_data.get("event_status", "upcoming"),
            "timestamp": datetime.utcnow().isoformat()
        }

        self.events.append(new_event)
        self._save_events()

        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "data_type": "event",
            "event": new_event,
            "message": "Event created successfully"
        }

    def update_event(self, event_id: str, event_data: Dict) -> Dict:
        """
        Update an existing event

        Args:
            event_id: Event identifier
            event_data: Updated event data

        Returns:
            Updated event or error
        """
        event_index = next((i for i, e in enumerate(self.events) if e["id"] == event_id), None)

        if event_index is None:
            return {
                "success": False,
                "error": f"Event not found: {event_id}",
                "timestamp": datetime.utcnow().isoformat()
            }

        # Update event
        for key, value in event_data.items():
            if key == "location" and isinstance(value, dict):
                if "latitude" in value:
                    self.events[event_index]["location"]["latitude"] = float(value["latitude"])
                if "longitude" in value:
                    self.events[event_index]["location"]["longitude"] = float(value["longitude"])
                if "name" in value:
                    self.events[event_index]["location"]["name"] = value["name"]
            elif key == "event_status":
                self.events[event_index]["event_status"] = value
            else:
                self.events[event_index][key] = value

        self.events[event_index]["timestamp"] = datetime.utcnow().isoformat()
        self._save_events()

        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "data_type": "event",
            "event": self.events[event_index],
            "message": "Event updated successfully"
        }

    def delete_event(self, event_id: str) -> Dict:
        """
        Delete an event

        Args:
            event_id: Event identifier

        Returns:
            Success or error
        """
        event_index = next((i for i, e in enumerate(self.events) if e["id"] == event_id), None)

        if event_index is None:
            return {
                "success": False,
                "error": f"Event not found: {event_id}",
                "timestamp": datetime.utcnow().isoformat()
            }

        # Prevent deletion of verified documented events
        if self.events[event_index]["provenance"] == "documented_news_report":
            return {
                "success": False,
                "error": "Cannot delete verified documented events",
                "timestamp": datetime.utcnow().isoformat()
            }

        deleted_event = self.events.pop(event_index)
        self._save_events()

        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "deleted_event": deleted_event,
            "message": "Event deleted successfully"
        }

    def get_events_overview(self) -> Dict:
        """
        Get events overview with data source information

        Returns:
            Events data source status and overview
        """
        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "data_type": "events_overview",
            "data_sources": {
                "public_event_api": {
                    "status": "not_available",
                    "description": "No public event API available for Vijayawada",
                    "note": "Events documented from news reports and manual entry"
                },
                "government_event_feeds": {
                    "status": "manual_dashboard_only",
                    "description": "NTR Police website provides traffic updates and road closures",
                    "url": "https://ntr-police-traffic-updates.pages.dev",
                    "note": "No public API for programmatic access"
                },
                "news_reports": {
                    "status": "available",
                    "description": "Events documented from verified news reports",
                    "sources": ["The Hindu", "The Hans India", "Deccan Chronicle", "Times of India"],
                    "note": "Verified events with clear provenance"
                },
                "manual_entry": {
                    "status": "supported",
                    "description": "Manual event entry supported for research purposes",
                    "note": "Distinguish verified from manually entered events"
                }
            },
            "current_events": {
                "total": len(self.events),
                "verified": len([e for e in self.events if e["verification_status"] == "verified"]),
                "unverified": len([e for e in self.events if e["verification_status"] == "unverified"]),
                "documented": len([e for e in self.events if e["provenance"] == "documented_news_report"]),
                "manual": len([e for e in self.events if e["provenance"] == "manual_entry"]),
                "hypothetical": len([e for e in self.events if e["provenance"] == "hypothetical"])
            },
            "limitations": [
                "No real-time event feed available",
                "Event attendance estimates approximate",
                "Affected roads information incomplete for some events",
                "No automated event detection or monitoring"
            ]
        }

    def close(self):
        """Cleanup resources"""
        if self.weather_service:
            self.weather_service.close()
