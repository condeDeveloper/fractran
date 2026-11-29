"""FRACTRAN: programas feitos so de fracoes, com um interpretador que pula lacos."""

from .maquina import rodar
from .programa import KILMINSTER, PRIMEGAME, Programa

__all__ = ['KILMINSTER', 'PRIMEGAME', 'Programa', 'rodar']
