# Project Overview

## Problem statement
Manual rental workflows make it difficult to discover vehicles, validate date availability, calculate rental charges and track booking status. Velora centralizes these activities in a web application.

## Objectives
1. Provide searchable car and bike inventory.
2. Allow registered customers to request rentals.
3. Prevent overlapping reservations for the same vehicle.
4. Calculate rental amount and deposit consistently.
5. Give administrators tools to maintain inventory and bookings.
6. Provide reusable domain services and automated tests.

## Actors
- Guest: browse inventory and create an account.
- Customer: book, pay in demo mode, view and cancel eligible bookings.
- Administrator: manage vehicles and booking status.

## Core workflow
Browse → select vehicle → choose dates → availability check → price calculation → demo payment → confirmation → booking history.

## Data entities
User, Vehicle and Booking are persisted through SQLAlchemy. The `core` package contains framework-independent domain rules.

## Future extensions
Driver assignment, branch/location management, vehicle maintenance persistence, insurance records, coupon administration, customer reviews, notifications, invoice PDFs, role permissions and payment gateway integration.
