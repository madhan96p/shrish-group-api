# ShRish Group API

## Overview

ShRish Group API is a comprehensive RESTful web service built with Flask that provides structured data about ShRish Group's business divisions - travel services (ShRish Travels) and construction services (ShRish Associates). The API is specifically designed for AI agents, SEO/AEO optimization, and third-party integrations. The application features advanced AI-optimized endpoints that provide intelligent responses to natural language queries about cab booking, construction services, and company information across Chennai and Tamil Nadu, India.

## Recent Enhancements (August 2025)

- **AI-Optimized Query System**: Added `/api/ai/query` endpoint that understands natural language queries like "I need a cab to airport" or "best engineer for home construction"
- **Comprehensive Service Data**: Enhanced with detailed pricing, booking processes, AI keywords, and specific response templates
- **Smart Response Generation**: AI endpoint provides context-rich answers tailored for different query intents (travel vs construction)
- **Interactive Documentation**: Enhanced documentation with live API testing capabilities
 
## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask-based Python web application with modular structure
- **Application Pattern**: Uses Flask application factory pattern with separate route definitions
- **Request Handling**: RESTful API design with JSON responses and proper HTTP status codes
- **Error Handling**: Centralized error handling with structured error responses
- **Configuration**: Environment-based configuration with fallback defaults

### Rate Limiting System
- **Implementation**: Custom in-memory rate limiting decorator using Python dictionaries
- **Strategy**: Per-IP address tracking with sliding window approach (100 requests per hour default)
- **Storage**: Temporary in-memory storage with automatic cleanup of expired entries
- **Response**: Returns HTTP 429 status with descriptive error messages when limits exceeded

### Data Management
- **Pattern**: Service layer architecture separating data logic from route handlers
- **Storage**: Static data served from Python modules (no external database dependency)
- **Services**: Dedicated service functions for different business domains (travel, construction, locations)
- **Validation**: Built-in location validation and service area checking

### Frontend Architecture
- **Template Engine**: Jinja2 templating with Bootstrap-based responsive design
- **Styling**: Bootstrap CSS with Replit dark theme integration
- **Icons**: Feather Icons for consistent iconography
- **Interactive Features**: JavaScript-enhanced API testing interface in documentation

### API Design Principles
- **RESTful Structure**: Standard HTTP methods with resource-based URLs
- **Response Format**: Consistent JSON structure with status, data, and metadata fields
- **Documentation**: Self-hosted interactive documentation with live API testing
- **Versioning**: URL-based versioning strategy (/api/ prefix)

### Security Measures
- **Proxy Support**: ProxyFix middleware for proper IP detection behind reverse proxies
- **Session Management**: Configurable session secrets with environment variable support
- **Input Validation**: Request parameter validation and sanitization
- **CORS Handling**: Prepared for cross-origin request support

## External Dependencies

### Core Framework Dependencies
- **Flask**: Primary web framework for request handling and routing
- **Werkzeug**: WSGI utilities including ProxyFix middleware for deployment

### Frontend Dependencies
- **Bootstrap CSS**: Responsive UI framework served via CDN
- **Feather Icons**: Icon library for consistent UI elements
- **Replit Theme**: Custom Bootstrap theme for dark mode support

### Development Dependencies
- **Python Logging**: Built-in logging for debugging and monitoring
- **Environment Variables**: OS environment integration for configuration management

### Deployment Considerations
- **WSGI Compatible**: Ready for deployment on WSGI servers (Gunicorn, uWSGI)
- **Static File Serving**: Configured for static asset delivery
- **Port Configuration**: Flexible port binding for various hosting environments
- **Debug Mode**: Configurable debug settings for development vs production