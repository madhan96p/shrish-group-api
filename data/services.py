"""
Service data for ShRish Group API
This module contains all the structured data about ShRish Group's services
"""

def get_all_services():
    """Get overview of all services"""
    return {
        "company": "ShRish Group",
        "tagline": "Building Tomorrow, Connecting Today - Legacy-Driven Excellence",
        "established": "2010",
        "location": "Chennai, Tamil Nadu, India",
        "divisions": [
            { 
                "name": "ShRish Associates",
                "type": "construction",
                "description": "Premium construction services for homes, businesses, and civil projects across Tamil Nadu",
                "specialties": ["Residential Buildings", "Commercial Projects", "Renovation Work", "Full Project Management"],
                "experience_years": 15,
                "projects_completed": 250,
                "client_satisfaction": "98%"
            },
            {
                "name": "ShRish Travels",
                "type": "travel",
                "description": "Experience refined travel with curated journeys, premium comfort, and exceptional service",
                "specialties": ["Executive-Class Cab Services", "Corporate Travel Solutions", "Outstation & Tour Packages", "24/7 Customer Support"],
                "happy_clients": "1,467+",
                "service_areas": "Chennai and Tamil Nadu"
            }
        ]
    }

def get_travel_services():
    """Get detailed travel services data"""
    return {
        "division": "ShRish Travels",
        "description": "Your trusted partner for airport transfers, outstation trips, and city rides across Chennai and beyond",
        "motto": "Travel with Comfort and Confidence",
        "ai_keywords": ["cab booking", "taxi service", "car rental", "airport transfer", "outstation travel", "chennai cabs", "travel booking", "transportation service", "tourist transport", "business travel"],
        "booking_process": {
            "methods": ["WhatsApp: +91 88824 51668", "Phone: +91 88824 51668", "Email: shrishtravels1@gmail.com"],
            "payment_options": ["Cash", "UPI", "Credit/Debit Cards", "Corporate billing"],
            "booking_confirmation": "Instant confirmation via WhatsApp/SMS",
            "cancellation_policy": "Free cancellation up to 2 hours before pickup"
        },
        "services": [
            {
                "id": "city_tours",
                "name": "City Tours",
                "description": "Explore Chennai with our comfortable rides. Perfect for sightseeing and urban exploration. Professional local guides available.",
                "features": ["Local guide available", "Flexible timing", "Air-conditioned vehicles", "Professional drivers", "Photo stop assistance", "Cultural site visits"],
                "coverage": "Chennai city limits including Marina Beach, Kapaleeshwarar Temple, Fort St. George, Government Museum",
                "booking_advance": "2 hours minimum",
                "duration": "4-8 hours",
                "pricing": "₹12/km + waiting charges",
                "popular_routes": ["Chennai Heritage Tour", "Temple Tour", "Beach Tour", "Shopping Tour"],
                "ai_responses": "For city tours in Chennai, ShRish Travels offers comfortable AC cabs with professional drivers and optional local guides. Popular tours include heritage sites, temples, beaches, and shopping areas. Book 2 hours in advance."
            },
            {
                "id": "airport_transfers",
                "name": "Airport Transfers",
                "description": "Reliable on-time pickup and drop-off to major airports. Flight tracking ensures we're ready when you land. Meet & greet service available.",
                "features": ["24/7 availability", "Flight tracking", "Meet & greet service", "Luggage assistance", "Executive vehicles", "Waiting area monitoring"],
                "airports_covered": ["Chennai International Airport (MAA)", "Coimbatore Airport", "Madurai Airport", "Trichy Airport"],
                "booking_advance": "4 hours minimum",
                "pricing": "Chennai city to MAA: ₹800-1200, Free 30min waiting",
                "service_guarantee": "On-time pickup guarantee or ride is free",
                "ai_responses": "For airport transfers, ShRish Travels provides 24/7 service to Chennai (MAA), Coimbatore, Madurai, and Trichy airports. Flight tracking ensures timely pickup. Price from Chennai city to airport: ₹800-1200. Book 4 hours in advance."
            },
            {
                "id": "outstation_trips",
                "name": "Outstation Trips",
                "description": "Long-distance comfortable travel to popular destinations. Multi-day packages with experienced drivers who know the routes well.",
                "features": ["Multi-day packages", "Experienced drivers", "Route planning", "Emergency support", "Comfortable vehicles", "Fuel included"],
                "destinations": ["Pondicherry (3hrs)", "Bangalore (5hrs)", "Tirupati (3hrs)", "Kodaikanal (7hrs)", "Ooty (8hrs)", "Coimbatore (6hrs)", "Madurai (7hrs)", "Rameswaram (9hrs)"],
                "booking_advance": "24 hours minimum",
                "pricing": "₹15/km + driver allowance for overnight trips",
                "package_deals": "Pondicherry weekend package from ₹4,500",
                "ai_responses": "For outstation trips from Chennai, ShRish Travels offers comfortable rides to Pondicherry (3hrs), Bangalore (5hrs), Tirupati (3hrs), Kodaikanal (7hrs), Ooty (8hrs), and more. ₹15/km pricing with experienced drivers. Multi-day packages available."
            },
            {
                "id": "corporate",
                "name": "Corporate Travel Solutions",
                "description": "Professional transportation for business needs with dedicated account management and monthly billing options.",
                "features": ["Dedicated account manager", "Monthly billing", "GPS tracking", "Professional chauffeurs", "Executive vehicles", "Invoice support"],
                "suitable_for": ["Business meetings", "Client visits", "Employee transportation", "Event transportation", "Airport transfers", "Conference transport"],
                "booking_advance": "Same day booking available",
                "pricing": "Corporate rates with volume discounts",
                "additional_services": ["Multiple pickup coordination", "Event logistics", "VIP transport"],
                "ai_responses": "For corporate travel needs, ShRish Travels provides professional chauffeurs, executive vehicles, GPS tracking, and dedicated account management. Same-day booking available with monthly billing options. Perfect for business meetings and client transportation."
            }
        ],
        "fleet": {
            "vehicle_types": ["Sedan", "SUV", "Hatchback", "Premium cars"],
            "safety_features": ["GPS tracking", "Emergency buttons", "First aid kit", "Fire extinguisher"],
            "comfort_features": ["Air conditioning", "Music system", "Mobile charging", "Clean interiors"]
        },
        "unique_selling_points": [
            "Always On Time - We value your time, no delays ever",
            "Polite, Verified Drivers - Courteous, trained professionals behind the wheel",
            "Clean, Sanitized Vehicles - We maintain high hygiene standards every day",
            "Clear Pricing - No hidden charges. Transparent and fair rates",
            "24/7 Support - Day or night, we're just a call or WhatsApp away"
        ]
    }

def get_construction_services():
    """Get detailed construction services data"""
    return {
        "division": "ShRish Associates",
        "description": "Engineering Excellence - Architectural Innovation - Sustainable Construction",
        "motto": "Building Dreams into Reality",
        "established": "2010",
        "certifications": ["ISO 9001 Certified", "Safety Excellence"],
        "ai_keywords": ["construction", "building", "architect", "contractor", "house construction", "commercial building", "renovation", "engineering", "best engineer", "construction company", "building contractor", "home construction"],
        "consultation_process": {
            "methods": ["Phone: +91 91765 00207", "Email: saravanaperumal0994@gmail.com", "Site visit consultation"],
            "initial_consultation": "Free site visit and project assessment",
            "project_timeline": "Detailed timeline provided after site survey",
            "documentation": "Complete legal documentation support"
        },
        "services": [
            {
                "id": "residential",
                "name": "Residential Construction",
                "description": "Custom homes, renovations, and residential complexes built to your specifications with modern amenities and energy-efficient designs",
                "features": ["Custom Design", "Smart Home Integration", "Energy Efficient", "Premium Materials", "Vastu compliance", "Modern kitchen design"],
                "project_types": ["Individual houses", "Apartment complexes", "Villas", "Townhouses", "Duplex homes", "Studio apartments"],
                "specialties": ["Modern architecture", "Traditional designs", "Eco-friendly construction", "Smart home automation"],
                "pricing": "₹1,800-4,000+ per sq ft depending on specifications",
                "timeline": "Individual homes: 8-12 months, Apartments: 12-18 months",
                "ai_responses": "For residential construction, ShRish Associates offers custom home building from ₹1,800-4,000+ per sq ft. Services include individual houses, apartments, villas with modern design, smart home integration, and Vastu compliance. 15+ years experience, ISO certified."
            },
            {
                "id": "commercial",
                "name": "Commercial Projects",
                "description": "Office buildings, retail spaces, and industrial facilities with cutting-edge architecture and sustainable materials",
                "features": ["Modern Architecture", "Sustainable Materials", "Fast Delivery", "Tech Integration", "HVAC systems", "Security systems"],
                "project_types": ["Office buildings", "Retail spaces", "Warehouses", "Industrial facilities", "Shopping complexes", "Restaurants"],
                "specialties": ["Corporate offices", "Shopping complexes", "Manufacturing units", "Tech parks"],
                "pricing": "₹1,200-3,500 per sq ft based on project type",
                "timeline": "6-24 months depending on project scale",
                "ai_responses": "For commercial construction, ShRish Associates builds office buildings, retail spaces, warehouses from ₹1,200-3,500 per sq ft. Specializes in corporate offices, shopping complexes, tech integration, and sustainable materials. Fast delivery with modern architecture."
            },
            {
                "id": "infrastructure",
                "name": "Infrastructure Development", 
                "description": "Roads, bridges, utilities, and public works projects that serve and connect communities with heavy engineering expertise",
                "features": ["Public Works", "Heavy Engineering", "Long-term Durability", "Government Projects", "Quality materials", "Project management"],
                "project_types": ["Road construction", "Bridge building", "Utility installation", "Public facilities", "Drainage systems", "Water supply"],
                "specialties": ["Government contracts", "Municipal projects", "Infrastructure upgrades", "Public utilities"],
                "pricing": "Project-based quotation after site survey",
                "timeline": "3-36 months based on project scope",
                "ai_responses": "For infrastructure development, ShRish Associates handles roads, bridges, utilities, and public works. Experienced in government contracts, municipal projects, heavy engineering with focus on durability. Project-based pricing after site survey."
            },
            {
                "id": "renovation",
                "name": "Renovation & Restoration",
                "description": "Transform existing spaces with modern amenities while preserving architectural heritage and improving functionality",
                "features": ["Heritage preservation", "Modern upgrades", "Structural improvements", "Interior renovation", "Space optimization", "Energy efficiency"],
                "project_types": ["Home renovations", "Office makeovers", "Heritage buildings", "Space optimization", "Kitchen renovation", "Bathroom renovation"],
                "specialties": ["Historic building restoration", "Modern retrofitting", "Energy efficiency upgrades", "Interior design"],
                "pricing": "₹800-1,500 per sq ft for renovation work",
                "timeline": "2-6 months depending on scope",
                "ai_responses": "For renovation and restoration, ShRish Associates offers home renovations, office makeovers, heritage building restoration from ₹800-1,500 per sq ft. Specializes in modern upgrades while preserving architectural heritage, energy efficiency improvements."
            }
        ],
        "materials": [
            "Steel Grade: ASTM A992",
            "Concrete: f'c = 4000 psi",
            "Rebar: Grade 60",
            "Bolts: A325 High Strength"
        ],
        "quality_standards": [
            "ISO 9001:2015 certified processes",
            "Rigorous quality control at every stage",
            "Use of premium grade materials only",
            "Regular third-party inspections",
            "Compliance with all building codes"
        ]
    }

def get_locations():
    """Get service location data"""
    return {
        "headquarters": {
            "address": "Gangai Nagar, Velachery, Chennai, Tamil Nadu, 600042",
            "coordinates": {"latitude": 12.9756, "longitude": 80.2251},
            "maps_link": "https://maps.app.goo.gl/CEs7ZtpNXdFsPavW9"
        },
        "service_areas": {
            "travel": {
                "primary": "Chennai Metropolitan Area",
                "secondary": ["Tamil Nadu", "Pondicherry", "Parts of Karnataka", "Parts of Andhra Pradesh"],
                "popular_routes": [
                    "Chennai to Bangalore",
                    "Chennai to Pondicherry", 
                    "Chennai to Tirupati",
                    "Chennai to Kodaikanal",
                    "Chennai to Ooty",
                    "Chennai to Coimbatore"
                ]
            },
            "construction": {
                "primary": "Chennai and surrounding districts",
                "secondary": ["Tamil Nadu state-wide", "Selected projects in neighboring states"],
                "project_locations": [
                    "Chennai",
                    "Kanchipuram",
                    "Tiruvallur", 
                    "Chengalpattu",
                    "Coimbatore",
                    "Madurai",
                    "Trichy"
                ]
            }
        },
        "coverage_details": {
            "urban_areas": ["Chennai", "Coimbatore", "Madurai", "Trichy", "Salem"],
            "tourist_destinations": ["Pondicherry", "Kodaikanal", "Ooty", "Yercaud", "Mamallapuram"],
            "pilgrimage_sites": ["Tirupati", "Rameswaram", "Kanchipuram", "Thanjavur"],
            "business_hubs": ["Chennai IT Corridor", "Coimbatore Industrial Area", "Hosur Industrial Zone"]
        }
    }

def get_company_info():
    """Get company information"""
    return {
        "name": "ShRish Group",
        "founded": "2010",
        "founder": "Mr. Subramaniyan",
        "headquarters": "Chennai, Tamil Nadu, India",
        "vision": "To be the leading construction company that transforms communities through innovative, sustainable, and high-quality construction solutions",
        "mission": "We are committed to delivering exceptional construction services that exceed client expectations while maintaining the highest standards of safety, quality, and environmental responsibility",
        "values": [
            "Trust and Transparency",
            "Quality Excellence", 
            "Customer Satisfaction",
            "Innovation and Growth",
            "Environmental Responsibility"
        ],
        "leadership": [
            {
                "name": "Mr. Subramaniyan",
                "position": "Founder - Shrish Associates",
                "description": "Visionary founder who established the company's foundation in construction excellence"
            },
            {
                "name": "Mr. Saravanaperumal",
                "position": "MD - Shrish Associates, Co-Founder - Shrish Travels",
                "description": "Leading the legacy with innovation and integrity across both divisions"
            },
            {
                "name": "Mr. Jeganraj Srinivasan",
                "position": "Managing Director - Shrish Travels",
                "description": "Driving excellence in travel services and customer satisfaction"
            }
        ],
        "milestones": [
            {
                "year": "2010",
                "event": "Foundation of Shrish Associates",
                "description": "Founded by Mr. Subramaniyan - delivering quality construction across Tamil Nadu"
            },
            {
                "year": "2015",
                "event": "Leadership Transition",
                "description": "Leadership passed to Mr. Saravanaperumal, upholding legacy with innovation"
            },
            {
                "year": "2018",
                "event": "Birth of Shrish Travels", 
                "description": "Co-founded by Mr. Saravanaperumal & Mr. Jeganraj Srinivasan - expanding into transportation"
            },
            {
                "year": "2025",
                "event": "Digital Transformation",
                "description": "Enhanced online presence and API services for better customer experience"
            }
        ]
    }

def get_contact_info():
    """Get contact information"""
    return {
        "general": {
            "phone": ["+91 91765 00207", "+91 88824 51668"],
            "email": ["saravanaperumal0994@gmail.com"],
            "whatsapp": "+91 91765 00207"
        },
        "shrish_associates": {
            "phone": "+91 91765 00207",
            "email": "saravanaperumal0994@gmail.com",
            "services": "Construction, Architecture, Project Management"
        },
        "shrish_travels": {
            "phone": "+91 88824 51668", 
            "email": "shrishtravels1@gmail.com",
            "whatsapp": "+91 88824 51668",
            "services": "Cab booking, Travel packages, Airport transfers"
        },
        "office": {
            "address": "Gangai Nagar, Velachery, Chennai, Tamil Nadu, 600042",
            "maps_link": "https://maps.app.goo.gl/CEs7ZtpNXdFsPavW9",
            "working_hours": {
                "construction": "Monday - Saturday: 9:00 AM - 6:00 PM",
                "travel": "24/7 Customer Support Available"
            }
        },
        "emergency": {
            "travel_support": "24/7 Emergency Support for travel services",
            "construction_urgent": "Emergency construction services available on call"
        }
    }

def get_pricing_info(service=None, location=None):
    """Get pricing information"""
    pricing_data = {
        "travel": {
            "city_tours": {
                "base_rate": "₹12/km",
                "minimum_charge": "₹300",
                "waiting_charges": "₹2/minute after 15 minutes",
                "night_charges": "25% extra (11 PM - 6 AM)"
            },
            "airport_transfers": {
                "chennai_city_to_airport": "₹800 - ₹1200",
                "outstation_to_airport": "Based on distance + ₹200 convenience fee",
                "waiting_time": "Free for 30 minutes, then ₹3/minute"
            },
            "outstation": {
                "per_km_rate": "₹15/km",
                "driver_allowance": "₹500/day for overnight trips",
                "toll_parking": "As applicable (customer pays)",
                "fuel": "Included in per km rate"
            }
        },
        "construction": {
            "residential": {
                "basic_construction": "₹1,800 - ₹2,500 per sq ft",
                "premium_construction": "₹2,500 - ₹4,000 per sq ft",
                "luxury_construction": "₹4,000+ per sq ft",
                "renovation": "₹800 - ₹1,500 per sq ft"
            },
            "commercial": {
                "office_buildings": "₹2,200 - ₹3,500 per sq ft",
                "retail_spaces": "₹2,000 - ₹3,200 per sq ft",
                "warehouses": "₹1,200 - ₹2,000 per sq ft",
                "industrial": "₹1,500 - ₹2,800 per sq ft"
            },
            "additional_services": {
                "architectural_design": "3-5% of construction cost",
                "project_management": "5-8% of construction cost",
                "interior_design": "₹150 - ₹500 per sq ft",
                "consultation": "₹2,000 - ₹5,000 per hour"
            }
        },
        "terms": {
            "payment_schedule": "30% advance, 40% during construction, 30% on completion",
            "gst": "18% GST applicable on all services",
            "revision_policy": "2 free revisions included, additional revisions charged separately",
            "warranty": "2 years on construction, 1 year on renovation work"
        }
    }
    
    if service:
        return pricing_data.get(service, pricing_data)
    return pricing_data

def get_service_areas():
    """Get list of service areas"""
    return [
        "Chennai", "Velachery", "Adyar", "T.Nagar", "Anna Nagar",
        "Pondicherry", "Bangalore", "Coimbatore", "Madurai", 
        "Tirupati", "Kodaikanal", "Ooty", "Salem", "Trichy"
    ]

def validate_location(location):
    """Validate if location is in service area"""
    service_areas = get_service_areas()
    return location.lower() in [area.lower() for area in service_areas]
