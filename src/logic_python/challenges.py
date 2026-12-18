"""Desafios de lógica de programação (tópico 01).

Cada função é pequena, pura e testável — rode `pytest -v` na raiz do repo.
Nomes em PT-BR com aliases em EN (is_palindrome, count_vowels, binary_search).
Material detalhado: topics/01-logica-python/.
"""
from __future__ import annotations

import unicodedata
from collections import deque


def fizzbuzz(n: int) -> list[str]:
    """Retorna ["1", "2", "Fizz", "4", "Buzz", ...] de 1 até n (inclusive)."""
    if n < 1:
        return []
    resultado: list[str] = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(str(i))
    return resultado


def _normalizar(texto: str) -> str:
    """Minúsculas, sem acentos e só com letras/números."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return "".join(c.lower() for c in sem_acento if c.isalnum())


def eh_palindromo(texto: str) -> bool:
    """True se o texto é palíndromo ignorando caixa, espaços, pontuação e acentos."""
    limpo = _normalizar(texto)
    return limpo == limpo[::-1]


def two_sum(numeros: list[int], alvo: int) -> tuple[int, int] | None:
    """Índices (i, j) com numeros[i] + numeros[j] == alvo, ou None. O(n) com dicionário."""
    vistos: dict[int, int] = {}
    for j, valor in enumerate(numeros):
        complemento = alvo - valor
        if complemento in vistos:
            return (vistos[complemento], j)
        vistos[valor] = j
    return None


def contar_vogais(texto: str) -> int:
    """Conta vogais (a, e, i, o, u), ignorando caixa e acentos."""
    return sum(1 for c in _normalizar(texto) if c in "aeiou")


def fibonacci(n: int) -> int:
    """n-ésimo número de Fibonacci (fib(0)=0, fib(1)=1), iterativo O(n)."""
    if n < 0:
        raise ValueError("n deve ser >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def busca_binaria(ordenados: list[int], alvo: int) -> int:
    """Índice de `alvo` em lista ordenada, ou -1 se ausente. O(log n)."""
    esquerda, direita = 0, len(ordenados) - 1
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if ordenados[meio] == alvo:
            return meio
        if ordenados[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return -1


# Aliases em inglês
is_palindrome = eh_palindromo
count_vowels = contar_vogais
binary_search = busca_binaria

__all__ = [
    "fizzbuzz", "eh_palindromo", "is_palindrome", "two_sum",
    "contar_vogais", "count_vowels", "fibonacci",
    "busca_binaria", "binary_search",
    "is_valid_parentheses", "moving_average",
]


def is_valid_parentheses(expression: str) -> bool:
    """Valida balanceamento de (), [] e {} usando pilha."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in expression:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


def moving_average(values: list[float], window_size: int) -> list[float]:
    """Calcula média móvel O(n) com janela deslizante."""
    if window_size <= 0:
        raise ValueError("window_size deve ser maior que zero")
    if not values or window_size > len(values):
        return []

    window: deque[float] = deque()
    running_sum = 0.0
    result: list[float] = []

    for value in values:
        window.append(value)
        running_sum += value
        if len(window) > window_size:
            running_sum -= window.popleft()
        if len(window) == window_size:
            result.append(round(running_sum / window_size, 4))

    return result
