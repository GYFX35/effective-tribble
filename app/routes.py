from app import app
from flask import jsonify, request, render_template

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/shipments')
def shipments():
    return render_template('shipments.html')

@app.route('/tools')
def tools():
    return render_template('tools.html')

@app.route('/companies')
def companies():
    return render_template('companies.html')

@app.route('/assistance')
def assistance():
    return render_template('assistance.html')

@app.route('/astronomy')
def astronomy():
    return render_template('astronomy.html')

@app.route('/supply_chain')
def supply_chain():
    return render_template('supply_chain.html')

@app.route('/data_engineering')
def data_engineering():
    return render_template('data_engineering.html')

@app.route('/incoterms')
def incoterms():
    return render_template('incoterms.html')

@app.route('/ai_services')
def ai_services():
    return render_template('ai_services.html')

@app.route('/master_tools')
def master_tools():
    return render_template('master_tools.html')

@app.route('/api/shipments', methods=['GET'])
def get_shipments():
    """
    API endpoint to retrieve a list of shipments.
    """
    shipments = [
        {
            'id': 'SH12345',
            'origin': 'New York, USA',
            'destination': 'London, UK',
            'status': 'In Transit'
        },
        {
            'id': 'SH67890',
            'origin': 'Shanghai, China',
            'destination': 'Los Angeles, USA',
            'status': 'Delivered'
        }
    ]
    return jsonify(shipments)

from app.ai import get_optimal_route, get_predictive_analytics, get_demand_forecast

@app.route('/api/optimal_route', methods=['POST'])
def optimal_route():
    """
    API endpoint to get the optimal route for a shipment.
    """
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid JSON payload.'}), 400

    origin = data.get('origin')
    destination = data.get('destination')

    if not origin or not destination:
        return jsonify({'error': 'Origin and destination are required.'}), 400

    route = get_optimal_route(origin, destination)
    return jsonify(route)

@app.route('/api/inventory', methods=['GET'])
def get_inventory():
    """
    API endpoint to retrieve inventory levels.
    """
    inventory = [
        {'item': 'Pallets', 'quantity': 500, 'location': 'Warehouse A'},
        {'item': 'Containers', 'quantity': 50, 'location': 'Port B'}
    ]
    return jsonify(inventory)

@app.route('/api/incoterms', methods=['GET'])
def get_incoterms():
    """
    API endpoint to retrieve Incoterms information.
    """
    incoterms = [
        {'code': 'EXW', 'name': 'Ex Works', 'description': 'Seller makes goods available at their premises.'},
        {'code': 'FOB', 'name': 'Free On Board', 'description': 'Seller delivers goods on board the vessel.'},
        {'code': 'CIF', 'name': 'Cost, Insurance and Freight', 'description': 'Seller pays for cost, insurance, and freight to destination port.'}
    ]
    return jsonify(incoterms)

@app.route('/api/predictive_analytics', methods=['POST'])
def predictive_analytics():
    data = request.get_json()
    result = get_predictive_analytics(data)
    return jsonify(result)

@app.route('/api/demand_forecast', methods=['POST'])
def demand_forecast():
    data = request.get_json()
    result = get_demand_forecast(data)
    return jsonify(result)

from app.data_engineering import get_data_insights

@app.route('/api/data_insights', methods=['GET'])
def data_insights():
    """
    API endpoint to retrieve data engineering insights.
    """
    insights = get_data_insights()
    return jsonify(insights)
