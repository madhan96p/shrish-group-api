"""
AI-optimized endpoints for comprehensive query responses
These endpoints are designed for AI agents to get detailed, context-rich answers
"""
from flask import jsonify, request
from app import app, rate_limit
from data.services import (
    get_travel_services, get_construction_services, get_company_info,
    get_contact_info, get_pricing_info, get_locations
)
import re

@app.route('/api/ai/query', methods=['GET'])
@rate_limit()
def ai_query_handler():
    """
    AI-optimized endpoint that provides comprehensive answers based on query intent
    Supports natural language queries about Shrish Group services
    """
    try:
        query = request.args.get('q', '').strip().lower()
        
        if not query:
            return jsonify({
                "error": "Missing query parameter",
                "message": "Please provide a query using the 'q' parameter",
                "example": "/api/ai/query?q=I need a cab to airport"
            }), 400
        
        # Analyze query intent and provide comprehensive response
        response_data = analyze_and_respond(query)
        
        return jsonify({
            "status": "success",
            "query": query,
            "data": response_data,
            "meta": {
                "intent_detected": response_data.get("intent", "general"),
                "confidence": "high",
                "response_type": "comprehensive"
            }
        })
        
    except Exception as e:
        app.logger.error(f"Error in ai_query_handler: {str(e)}")
        return jsonify({
            "error": "Query processing failed",
            "message": "Unable to process the query at this time"
        }), 500

def analyze_and_respond(query):
    """Analyze query intent and provide comprehensive response"""
    
    # Travel-related keywords
    travel_keywords = [
        'cab', 'taxi', 'car', 'ride', 'transport', 'travel', 'airport', 'booking',
        'pickup', 'drop', 'outstation', 'tour', 'city', 'chennai', 'bangalore',
        'pondicherry', 'tirupati', 'kodaikanal', 'ooty', 'coimbatore'
    ]
    
    # Construction-related keywords
    construction_keywords = [
        'construction', 'building', 'house', 'home', 'architect', 'engineer',
        'contractor', 'renovation', 'commercial', 'residential', 'infrastructure',
        'project', 'build', 'design', 'construct'
    ]
    
    # Determine intent
    if any(keyword in query for keyword in travel_keywords):
        return get_travel_ai_response(query)
    elif any(keyword in query for keyword in construction_keywords):
        return get_construction_ai_response(query)
    else:
        return get_general_ai_response(query)

def get_travel_ai_response(query):
    """Generate comprehensive travel service response"""
    travel_data = get_travel_services()
    contact_data = get_contact_info()
    
    # Specific responses based on query content
    response = {
        "intent": "travel_services",
        "service_type": "Shrish Travels",
        "comprehensive_answer": "",
        "quick_booking": {
            "whatsapp": "+91 88824 51668",
            "phone": "+91 88824 51668",
            "message": "WhatsApp booking available 24/7"
        },
        "services_available": []
    }
    
    if 'airport' in query:
        response["comprehensive_answer"] = (
            "For airport transfers, Shrish Travels provides 24/7 reliable service to Chennai (MAA), "
            "Coimbatore, Madurai, and Trichy airports. Flight tracking ensures timely pickup. "
            "Pricing: Chennai city to MAA airport ₹800-1200 with free 30-minute waiting. "
            "Book 4 hours in advance via WhatsApp +91 88824 51668. Meet & greet service available."
        )
        response["services_available"] = [travel_data["services"][1]]  # Airport transfers
        
    elif any(word in query for word in ['outstation', 'bangalore', 'pondicherry', 'tirupati', 'kodaikanal', 'ooty']):
        response["comprehensive_answer"] = (
            "For outstation trips, Shrish Travels offers comfortable rides to popular destinations: "
            "Pondicherry (3hrs), Bangalore (5hrs), Tirupati (3hrs), Kodaikanal (7hrs), Ooty (8hrs), "
            "Coimbatore (6hrs), Madurai (7hrs). Pricing at ₹15/km with experienced drivers. "
            "Multi-day packages available. Book 24 hours in advance."
        )
        response["services_available"] = [travel_data["services"][2]]  # Outstation trips
        
    elif 'city' in query or 'tour' in query:
        response["comprehensive_answer"] = (
            "For Chennai city tours, Shrish Travels offers AC cabs with professional drivers and "
            "optional local guides. Popular tours include heritage sites (Fort St. George, Government Museum), "
            "temples (Kapaleeshwarar), beaches (Marina Beach), and shopping areas. "
            "Pricing: ₹12/km + waiting charges. Book 2 hours in advance."
        )
        response["services_available"] = [travel_data["services"][0]]  # City tours
        
    else:
        response["comprehensive_answer"] = (
            "Shrish Travels offers comprehensive cab services in Chennai: city tours, airport transfers, "
            "outstation trips, and corporate travel. 24/7 availability with professional drivers, "
            "GPS tracking, and clean sanitized vehicles. Book via WhatsApp +91 88824 51668 or phone. "
            "Transparent pricing with no hidden charges."
        )
        response["services_available"] = travel_data["services"]
    
    response["contact_details"] = contact_data["Shrish_travels"]
    response["pricing_info"] = "Transparent pricing - City: ₹12/km, Airport: ₹800-1200, Outstation: ₹15/km"
    
    return response

def get_construction_ai_response(query):
    """Generate comprehensive construction service response"""
    construction_data = get_construction_services()
    contact_data = get_contact_info()
    
    response = {
        "intent": "construction_services",
        "service_type": "Shrish Associates",
        "comprehensive_answer": "",
        "consultation": {
            "phone": "+91 91765 00207",
            "email": "saravanaperumal0994@gmail.com",
            "free_consultation": "Free site visit and project assessment"
        },
        "services_available": []
    }
    
    if any(word in query for word in ['house', 'home', 'residential']):
        response["comprehensive_answer"] = (
            "For residential construction, Shrish Associates offers custom home building from "
            "₹1,800-4,000+ per sq ft. Services include individual houses, apartments, villas with "
            "modern design, smart home integration, and Vastu compliance. 15+ years experience, "
            "ISO 9001 certified. Timeline: 8-12 months for individual homes. Free consultation available."
        )
        response["services_available"] = [construction_data["services"][0]]  # Residential
        
    elif any(word in query for word in ['commercial', 'office', 'shop', 'warehouse']):
        response["comprehensive_answer"] = (
            "For commercial construction, Shrish Associates builds office buildings, retail spaces, "
            "warehouses from ₹1,200-3,500 per sq ft. Specializes in corporate offices, shopping complexes, "
            "tech integration, and sustainable materials. Fast delivery with modern architecture. "
            "Timeline: 6-24 months depending on project scale."
        )
        response["services_available"] = [construction_data["services"][1]]  # Commercial
        
    elif 'renovation' in query:
        response["comprehensive_answer"] = (
            "For renovation and restoration, Shrish Associates offers home renovations, office makeovers, "
            "heritage building restoration from ₹800-1,500 per sq ft. Specializes in modern upgrades "
            "while preserving architectural heritage, energy efficiency improvements. Timeline: 2-6 months."
        )
        response["services_available"] = [construction_data["services"][3]]  # Renovation
        
    elif any(word in query for word in ['engineer', 'best engineer', 'contractor']):
        response["comprehensive_answer"] = (
            "Shrish Associates has 15+ years of engineering excellence with ISO 9001 certification. "
            "Expert team handles residential, commercial, infrastructure, and renovation projects. "
            "Founded by Mr. Subramaniyan, now led by Mr. Saravanaperumal. 250+ projects completed "
            "with 98% client satisfaction. Free site consultation available."
        )
        response["services_available"] = construction_data["services"]
        
    else:
        response["comprehensive_answer"] = (
            "Shrish Associates provides comprehensive construction services: residential (₹1,800-4,000+ per sq ft), "
            "commercial (₹1,200-3,500 per sq ft), infrastructure, and renovation (₹800-1,500 per sq ft). "
            "15+ years experience, ISO 9001 certified, 250+ projects completed. "
            "Free consultation: +91 91765 00207"
        )
        response["services_available"] = construction_data["services"]
    
    response["contact_details"] = contact_data["Shrish_associates"]
    response["credentials"] = "15+ years experience, ISO 9001 certified, 250+ projects, 98% satisfaction"
    
    return response

def get_general_ai_response(query):
    """Generate general company information response"""
    company_data = get_company_info()
    contact_data = get_contact_info()
    
    return {
        "intent": "general_inquiry",
        "service_type": "Shrish Group",
        "comprehensive_answer": (
            "Shrish Group is a Chennai-based family business with two divisions: Shrish Travels "
            "(cab services, airport transfers, outstation trips) and Shrish Associates (construction, "
            "architecture, renovation). Founded in 2010 by Mr. Subramaniyan, now led by "
            "Mr. Saravanaperumal and Mr. Jeganraj Srinivasan. Serving Chennai and Tamil Nadu "
            "with 15+ years of excellence."
        ),
        "divisions": [
            {
                "name": "Shrish Travels",
                "contact": "+91 88824 51668",
                "services": "Cab booking, airport transfers, outstation trips"
            },
            {
                "name": "Shrish Associates", 
                "contact": "+91 91765 00207",
                "services": "Construction, architecture, renovation"
            }
        ],
        "contact_details": contact_data["general"],
        "headquarters": "Gangai Nagar, Velachery, Chennai, Tamil Nadu, 600042"
    }

@app.route('/api/ai/suggestions', methods=['GET'])
@rate_limit()
def ai_suggestions():
    """Provide smart suggestions for common queries"""
    return jsonify({
        "status": "success",
        "data": {
            "common_queries": [
                "I need a cab to airport",
                "Book outstation trip to Pondicherry",
                "Need house construction cost",
                "Best engineer for home building",
                "Office renovation services",
                "Chennai city tour packages"
            ],
            "quick_actions": [
                {
                    "action": "Book cab",
                    "contact": "WhatsApp +91 88824 51668",
                    "service": "Shrish Travels"
                },
                {
                    "action": "Construction consultation",
                    "contact": "Call +91 91765 00207",
                    "service": "Shrish Associates"
                }
            ]
        }
    })