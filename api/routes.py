from flask import jsonify, request
from app import app, rate_limit
from data.services import (
    get_all_services, get_travel_services, get_construction_services,
    get_locations, get_company_info, get_contact_info, get_pricing_info,
    get_service_areas, validate_location
)

@app.route('/api/services', methods=['GET'])
@rate_limit()
def api_services(): 
    """Get all services overview"""
    try:
        services = get_all_services()
        return jsonify({
            "status": "success",
            "data": services,
            "meta": {
                "total_services": len(services.get("divisions", [])),
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_services: {str(e)}")
        return jsonify({
            "error": "Service data unavailable",
            "message": "Unable to retrieve services data at this time"
        }), 500

@app.route('/api/services/travel', methods=['GET'])
@rate_limit()
def api_travel_services():
    """Get detailed travel services data"""
    try:
        location = request.args.get('location', '').strip()
        service_type = request.args.get('type', '').strip()
        
        travel_data = get_travel_services()
        
        # Filter by location if specified
        if location and not validate_location(location):
            return jsonify({
                "error": "Invalid location",
                "message": f"Location '{location}' is not in our service area",
                "available_locations": get_service_areas()
            }), 400
        
        # Filter by service type if specified
        if service_type:
            valid_types = ["city_tours", "airport_transfers", "outstation_trips", "corporate"]
            if service_type not in valid_types:
                return jsonify({
                    "error": "Invalid service type",
                    "message": f"Service type '{service_type}' not available",
                    "available_types": valid_types
                }), 400
        
        return jsonify({
            "status": "success",
            "data": travel_data,
            "filters": {
                "location": location or "all",
                "service_type": service_type or "all"
            },
            "meta": {
                "service_count": len(travel_data.get("services", [])),
                "coverage_area": "Chennai and Tamil Nadu",
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_travel_services: {str(e)}")
        return jsonify({
            "error": "Travel services data unavailable",
            "message": "Unable to retrieve travel services data at this time"
        }), 500

@app.route('/api/services/construction', methods=['GET'])
@rate_limit()
def api_construction_services():
    """Get detailed construction services data"""
    try:
        project_type = request.args.get('type', '').strip()
        
        construction_data = get_construction_services()
        
        # Filter by project type if specified
        if project_type:
            valid_types = ["residential", "commercial", "infrastructure", "renovation"]
            if project_type not in valid_types:
                return jsonify({
                    "error": "Invalid project type",
                    "message": f"Project type '{project_type}' not available",
                    "available_types": valid_types
                }), 400
        
        return jsonify({
            "status": "success",
            "data": construction_data,
            "filters": {
                "project_type": project_type or "all"
            },
            "meta": {
                "total_projects": 250,
                "years_experience": 15,
                "client_satisfaction": "98%",
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_construction_services: {str(e)}")
        return jsonify({
            "error": "Construction services data unavailable",
            "message": "Unable to retrieve construction services data at this time"
        }), 500

@app.route('/api/locations', methods=['GET'])
@rate_limit()
def api_locations():
    """Get service location data"""
    try:
        service = request.args.get('service', '').strip()
        
        locations = get_locations()
        
        # Filter by service if specified
        if service and service not in ["travel", "construction", "all"]:
            return jsonify({
                "error": "Invalid service filter",
                "message": f"Service '{service}' not recognized",
                "available_services": ["travel", "construction", "all"]
            }), 400
        
        return jsonify({
            "status": "success",
            "data": locations,
            "filters": {
                "service": service or "all"
            },
            "meta": {
                "primary_location": "Chennai, Tamil Nadu",
                "service_radius": "Tamil Nadu and neighboring states",
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_locations: {str(e)}")
        return jsonify({
            "error": "Location data unavailable",
            "message": "Unable to retrieve location data at this time"
        }), 500

@app.route('/api/company', methods=['GET'])
@rate_limit()
def api_company():
    """Get company information"""
    try:
        company_data = get_company_info()
        return jsonify({
            "status": "success",
            "data": company_data,
            "meta": {
                "founded": "2010",
                "divisions": 2,
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_company: {str(e)}")
        return jsonify({
            "error": "Company information unavailable",
            "message": "Unable to retrieve company information at this time"
        }), 500

@app.route('/api/contact', methods=['GET'])
@rate_limit()
def api_contact():
    """Get contact information"""
    try:
        contact_data = get_contact_info()
        return jsonify({
            "status": "success",
            "data": contact_data,
            "meta": {
                "response_time": "Within 24 hours",
                "support_hours": "24/7 for travel services",
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_contact: {str(e)}")
        return jsonify({
            "error": "Contact information unavailable",
            "message": "Unable to retrieve contact information at this time"
        }), 500

@app.route('/api/pricing', methods=['GET'])
@rate_limit()
def api_pricing():
    """Get pricing information"""
    try:
        service = request.args.get('service', '').strip()
        location = request.args.get('location', '').strip()
        
        if service and service not in ["travel", "construction"]:
            return jsonify({
                "error": "Invalid service",
                "message": f"Service '{service}' not available",
                "available_services": ["travel", "construction"]
            }), 400
        
        pricing_data = get_pricing_info(service, location)
        return jsonify({
            "status": "success",
            "data": pricing_data,
            "filters": {
                "service": service or "all",
                "location": location or "all"
            },
            "meta": {
                "currency": "INR",
                "pricing_model": "Transparent, no hidden charges",
                "last_updated": "2025-08-07T00:00:00Z"
            }
        })
    except Exception as e:
        app.logger.error(f"Error in api_pricing: {str(e)}")
        return jsonify({
            "error": "Pricing information unavailable",
            "message": "Unable to retrieve pricing information at this time"
        }), 500

@app.route('/api/health', methods=['GET'])
def api_health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "ShRish Group API",
        "version": "1.0.0",
        "timestamp": "2025-08-07T00:00:00Z"
    })
