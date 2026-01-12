from app.scrapper import Scrapper
from functools import wraps

import logging
from flask import Blueprint, request, jsonify

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

blueprint = Blueprint('consults', __name__)

def token_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'error': 'Token format invalid. Use: Bearer <token>'}), 401
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        if token != 'apifipefelipe2026':
            return jsonify({'error': 'Token is invalid'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function

@blueprint.route('/consults/<placa>', methods=['GET'])
@token_required
def consult(placa):
    try:
        logger.info(f'Consultando placa: {placa}')
        scrapper = Scrapper()
        result = scrapper.consultar_placa(placa)
        return jsonify(result)
    except Exception as e:
        logger.error(f'Erro ao consultar placa: {placa}')
        return jsonify({'error': str(e)}), 500