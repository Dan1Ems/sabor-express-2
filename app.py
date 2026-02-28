from modelos.restaurante import Restaurante

restaurante_praca = Restaurante('Praca', 'Gourmet')
restaurante_praca.receber_avaliacao('Daniel', 8)
restaurante_praca.receber_avaliacao('Livia', 7)
restaurante_praca.receber_avaliacao('Gustavo', 2)

def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()