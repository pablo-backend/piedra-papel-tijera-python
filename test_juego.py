import unittest
from unittest.mock import patch

import juego


class DecidirResultadoTest(unittest.TestCase):
    def test_todas_las_combinaciones(self):
        casos = {
            ("piedra", "piedra"): "empate",
            ("piedra", "papel"): "derrota",
            ("piedra", "tijera"): "victoria",
            ("papel", "piedra"): "victoria",
            ("papel", "papel"): "empate",
            ("papel", "tijera"): "derrota",
            ("tijera", "piedra"): "derrota",
            ("tijera", "papel"): "victoria",
            ("tijera", "tijera"): "empate",
        }
        for (jugador, computadora), esperado in casos.items():
            with self.subTest(jugador=jugador, computadora=computadora):
                self.assertEqual(
                    juego.decidir_resultado(jugador, computadora), esperado
                )

    def test_rechaza_jugadas_desconocidas(self):
        for jugadas in (("lagarto", "piedra"), ("piedra", "lagarto")):
            with self.subTest(jugadas=jugadas), self.assertRaises(ValueError):
                juego.decidir_resultado(*jugadas)


@patch("builtins.print")
class PartidaTest(unittest.TestCase):
    def test_acepta_numero_o_nombre(self, _print):
        for respuesta in ("2", "papel", " PAPEL "):
            with self.subTest(respuesta=respuesta):
                with patch("builtins.input", return_value=respuesta):
                    self.assertEqual(juego.pedir_jugada(), "papel")

    @patch("builtins.input", side_effect=["9", "", "3"])
    def test_insiste_hasta_recibir_una_opcion_valida(self, _input, _print):
        self.assertEqual(juego.pedir_jugada(), "tijera")

    @patch("juego.random.choice", side_effect=["tijera", "papel", "piedra"])
    @patch("builtins.input", side_effect=["1", "1", "1", "4"])
    def test_acumula_el_marcador(self, _input, _choice, mock_print):
        juego.main()
        self.assertEqual(
            mock_print.call_args.args[0],
            "Marcador: 1 ganadas, 1 perdidas, 1 empatadas",
        )


if __name__ == "__main__":
    unittest.main()
