
# Database Structure

This directory documents the Google Sheets data structure used by ZIGZAG BAGS automation.

## 1. Products Sheet

Stores the approved product catalog.

Suggested fields:

- Product ID
- Model Name
- Color
- Description
- Price
- Stock Availability
- Product Image URL

## 2. Customers Sheet

Stores customer information.

Suggested fields:

- Customer ID
- Customer Name
- WhatsApp Number
- Address

## 3. Orders Sheet

Stores customer orders.

Suggested fields:

- Order ID
- Customer Name
- Phone Number
- Product Model
- Color
- Quantity
- Total Price
- Delivery Address
- Order Status
- Order Date

## Data Management Rules

- Google Sheets is the source of truth for product prices.
- Never invent prices or stock availability.
- Validate order details before registration.
- Protect customer personal information.
- Do not publish real customer data.

## Status

Database structure documentation is under development.
