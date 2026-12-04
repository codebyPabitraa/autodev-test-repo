from src.api.endpoints import validate_input

@app.route('/api/endpoint', methods=['POST'])
def endpoint():
  data = request.get_json()
  if not validate_input(data):
    return 'Invalid input', 400