class Pedido:
    def __init__(self, total, ubicacion, es_riesgoso):
        self.total= total
        self.ubicacion= ubicacion
        self.es_riesgoso= es_riesgoso

def procesar_pedido(pedido):
    # ¿Qué significa toda esta lógica booleana?
    es_elegible_para_envio = pedido.total > 100 and pedido.ubicacion in ["MX", "CO", "PE"] and not pedido.es_riesgoso
    if es_elegible_para_envio:
        enviar_pedido(pedido)
        
def enviar_pedido(pedido):
    pass
