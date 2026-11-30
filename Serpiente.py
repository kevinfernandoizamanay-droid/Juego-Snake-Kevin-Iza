import pygame
import random
import sys

# ==========================================
# INICIALIZACION Y CONFIGURACION
# ==========================================
pygame.init()

ANCHO = 600
ALTO = 500
TAMANO = 20
VELOCIDAD_INICIAL = 10

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("SNAKE GAME - Kevin Iza")
reloj = pygame.time.Clock()

# Colores
FONDO = (15, 25, 25)
VERDE = (0, 255, 120)
VERDE_OSCURO = (0, 150, 75)
ROJO = (255, 65, 65)
BLANCO = (255, 255, 255)
AMARILLO = (255, 220, 70)

# Fuentes
fuente_titulo = pygame.font.SysFont("Arial", 55, bold=True)
fuente_normal = pygame.font.SysFont("Arial", 28)
fuente_pequena = pygame.font.SysFont("Arial", 20)


def mostrar_texto(mensaje, fuente, color, x, y):
    """Dibuja un texto centrado en la pantalla."""
    imagen = fuente.render(mensaje, True, color)
    rectangulo = imagen.get_rect(center=(x, y))
    pantalla.blit(imagen, rectangulo)


def generar_comida(serpiente):
    """Selecciona una celda libre dentro del area de juego."""
    posiciones_libres = []

    for x in range(0, ANCHO, TAMANO):
        for y in range(40, ALTO, TAMANO):
            if (x, y) not in serpiente:
                posiciones_libres.append((x, y))

    if posiciones_libres:
        return random.choice(posiciones_libres)
    return None


def jugar():
    """Ejecuta una partida y devuelve la puntuacion obtenida."""
    serpiente = [(300, 240), (280, 240), (260, 240)]
    direccion = (TAMANO, 0)
    comida = generar_comida(serpiente)
    puntos = 0
    velocidad = VELOCIDAD_INICIAL
    jugando = True

    while jugando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP and direccion != (0, TAMANO):
                    direccion = (0, -TAMANO)
                elif evento.key == pygame.K_DOWN and direccion != (0, -TAMANO):
                    direccion = (0, TAMANO)
                elif evento.key == pygame.K_LEFT and direccion != (TAMANO, 0):
                    direccion = (-TAMANO, 0)
                elif evento.key == pygame.K_RIGHT and direccion != (-TAMANO, 0):
                    direccion = (TAMANO, 0)

        cabeza = (
            serpiente[0][0] + direccion[0],
            serpiente[0][1] + direccion[1]
        )

        comiendo = cabeza == comida
        cuerpo_a_comprobar = serpiente if comiendo else serpiente[:-1]

        # Detectar colisiones con los limites y con el cuerpo.
        if (
            cabeza[0] < 0 or cabeza[0] >= ANCHO
            or cabeza[1] < 40 or cabeza[1] >= ALTO
            or cabeza in cuerpo_a_comprobar
        ):
            jugando = False
            continue

        serpiente.insert(0, cabeza)

        if comiendo:
            puntos += 10
            comida = generar_comida(serpiente)
            velocidad = min(velocidad + 0.5, 20)
            if comida is None:
                jugando = False
        else:
            serpiente.pop()

        # Dibujar escenario, barra de puntos, comida y serpiente.
        pantalla.fill(FONDO)
        pygame.draw.rect(pantalla, VERDE_OSCURO, (0, 0, ANCHO, 40))
        mostrar_texto(f"PUNTOS: {puntos}", fuente_pequena, BLANCO, 100, 20)

        if comida is not None:
            pygame.draw.rect(
                pantalla, ROJO,
                (comida[0], comida[1], TAMANO, TAMANO),
                border_radius=6
            )

        for indice, parte in enumerate(serpiente):
            color = VERDE if indice == 0 else VERDE_OSCURO
            pygame.draw.rect(
                pantalla, color,
                (parte[0], parte[1], TAMANO, TAMANO),
                border_radius=5
            )

        pygame.display.update()
        reloj.tick(velocidad)

    return puntos


def pantalla_inicio():
    """Muestra la pantalla inicial y espera la barra espaciadora."""
    esperando = True

    while esperando:
        pantalla.fill(FONDO)
        mostrar_texto("SNAKE GAME", fuente_titulo, VERDE, ANCHO // 2, 150)
        mostrar_texto(
            "EL JUEGO DE LA SERPIENTE", fuente_normal,
            BLANCO, ANCHO // 2, 220
        )
        mostrar_texto(
            "Presiona ESPACIO para jugar", fuente_normal,
            AMARILLO, ANCHO // 2, 310
        )
        mostrar_texto(
            "Usa las flechas para moverte", fuente_pequena,
            BLANCO, ANCHO // 2, 360
        )
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                esperando = False


def pantalla_game_over(puntos):
    """Muestra el resultado y permite reiniciar o salir."""
    esperando = True

    while esperando:
        pantalla.fill(FONDO)
        mostrar_texto("GAME OVER", fuente_titulo, ROJO, ANCHO // 2, 150)
        mostrar_texto(
            f"Puntuacion final: {puntos}", fuente_normal,
            BLANCO, ANCHO // 2, 230
        )
        mostrar_texto(
            "ESPACIO: Volver a jugar", fuente_normal,
            AMARILLO, ANCHO // 2, 310
        )
        mostrar_texto("ESC: Salir", fuente_pequena, BLANCO, ANCHO // 2, 360)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    esperando = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def main():
    """Controla el ciclo de inicio, partida y pantalla final."""
    while True:
        pantalla_inicio()
        puntos = jugar()
        pantalla_game_over(puntos)


if __name__ == "__main__":
    main()
