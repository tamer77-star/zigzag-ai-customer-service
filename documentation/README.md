
# Project Documentation

This directory contains the technical documentation for the ZIGZAG AI Customer Service Automation project.

## System Architecture

The system integrates the following components:

- WhatsApp Business Cloud API: Customer communication.
- n8n Cloud: Workflow orchestration.
- OpenAI: AI-powered message understanding and responses.
- Google Sheets: Product catalog and order records.

## Workflow Documentation

### WF01 - Incoming WhatsApp Messages

Receives incoming WhatsApp messages, extracts customer information, normalizes message data, and validates incoming events.

### WF02 - AI Customer Service Agent

Processes customer inquiries and generates appropriate responses.

### WF03 - Product Search

Retrieves product information and approved prices from Google Sheets.

### WF04 - Order Management

Collects customer details and manages order confirmation and registration.

### WF05 - Human Handoff

Transfers conversations to a human customer service representative when required.

## Security Guidelines

- Protect API credentials.
- Do not publish customer personal information.
- Sanitize workflow exports before sharing.
