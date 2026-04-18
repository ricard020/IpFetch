import requests

def get_public_ip():
    """
    Obtiene la dirección IP pública de la máquina.
    Returns:
        str: La dirección IP pública si tiene éxito, None en caso contrario.
    """
    try:
        # Usamos un servicio web que devuelve la IP pública en texto plano
        response = requests.get('https://api.ipify.org', timeout=10)
        # Verificamos que la solicitud fue exitosa (código 200)
        if response.status_code == 200:
            return response.text
        else:
            return None
    except requests.exceptions.RequestException:
        return None
