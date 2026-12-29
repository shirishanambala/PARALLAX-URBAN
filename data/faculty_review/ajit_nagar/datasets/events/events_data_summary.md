# Events Data Summary - Ajit Singh Nagar

## Dataset Overview

**Dataset Name:** Event Records

**File:** `events.json`

**Format:** JSON

**Original Source:** News reports (The Hindu, Times of India, Deccan Chronicle, NDMA Situation Reports)

**Date Range:** 2024-2026

**Record Count:** 5 events

**Geographic Coverage:** Vijayawada city (including Ajit Singh Nagar area)

## Event Types

- Festival (Dasara Sarannavaratri)
- Public event (Vijayawada Utsav)
- Religious (Bhavani Mandala Deeksha Mahotsavam)
- Emergency (September 2024 flood event)
- Road closure (West Bypass Flyover Works)

## Data Fields

Each event record contains:
- Event ID
- Event type
- Event name
- Location (name, latitude, longitude)
- Start time
- End time
- Expected attendance (qualitative)
- Affected roads
- Source references
- Verification status
- Provenance
- Status
- Timestamp

## Sample Events

### 1. Dasara Sarannavaratri 2026
- **Location:** Sri Kanaka Durga Temple, Indrakeeladri
- **Date:** 2026-10-11 to 2026-10-20
- **Expected Attendance:** Large (devotees from Andhra Pradesh, Telangana, Tamil Nadu, Karnataka)
- **Affected Roads:** Pamula Kaluva Junction, PCR Junction, Prakasam Statue, Gadda Bomma Centre
- **Sources:** The Hindu, The Hans India

### 2. September 2024 Flood Event
- **Location:** Vijayawada city (Budameru breaches)
- **Date:** 2024-08-27 to 2024-09-04
- **Impact:** NH-65 closure for 30 hours, 334.2 mm rainfall
- **Sources:** The Hindu, Times of India, Hindu BusinessLine, NDMA Situation Reports

## Data Quality

**Quantitative Data:** ❌ MISSING
- No quantitative attendance counts
- No traffic impact measurements
- No parking occupancy measurements

**Qualitative Data:** ✅ AVAILABLE
- Event names and types
- Event locations
- Event dates and times
- Qualitative attendance estimates ("Large", "Hundreds of devotees")
- Affected road names

**Verification Status:** Most events are verified with news report sources

## Usage in Project

**Backend Service:** `backend/app/services/event_service.py`

**API Endpoints:**
- `/api/events/` (all events)
- `/api/events/{event_id}` (event details)

**Frontend Display:** Events dashboard

## Demonstration for Faculty Review

**Open File:** Text editor

**Show:**
- 5 documented events
- Event types and dates
- Event locations
- Qualitative attendance estimates
- News report sources

**Clarify:**
- Attendance is qualitative only, not quantitative
- No traffic counts or parking measurements
- No quantitative impact data

**API Demo:** Open frontend at http://localhost:5173 → Events tab

## Important Distinctions

1. **Qualitative ≠ Quantitative:** Event records contain qualitative attendance estimates ("Large", "Hundreds of devotees"), not actual headcounts.

2. **Events ≠ Traffic/Parking Data:** Event records document event locations and qualitative impacts, but do NOT contain quantitative traffic counts or parking occupancy measurements.

3. **News Reports ≠ Ground Truth:** Event records are compiled from news reports, which may have errors or biases. They are not verified ground truth data.
