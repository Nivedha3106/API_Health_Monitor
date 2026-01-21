# API Health Monitoring System (Initial Version)

## Overview
This project is a simple, self-hosted API Health Monitoring system.

The goal of this implementation is to periodically check the health of API endpoints, detect meaningful health state changes, and notify when such changes occur.  

---

## What This Version Does

- Runs a simple API service to simulate healthy, failing, and slow endpoints
- Periodically checks the health of configured API endpoints
- Measures response latency
- Detects health state changes (HEALTHY ↔ UNHEALTHY)
- Triggers alerts only when the state changes
- Stores the previous health state locally for comparison

---

