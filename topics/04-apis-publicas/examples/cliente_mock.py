"""Cliente de API pública com transporte injetável (só stdlib).

Em produção o transporte usa urllib; nos testes, um transporte falso
responde sem rede — é assim que se testa consumo de API de forma confiável.
"""
from __future__ import annotations

import json
import urllib.request
from typing import Callable

# transporte(url, headers) -> (status, corpo_bytes)
Transporte = Callable[[str, dict], tuple[int, bytes]]


def transporte_urllib(url: str, headers: dict) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=10) as resp:  # noqa: S310 (URL do chamador)
        return resp.status, resp.read()


class ClienteAPI:
    def __init__(self, base_url: str, api_key: str | None = None,
                 transporte: Transporte = transporte_urllib) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.transporte = transporte

    def get_json(self, caminho: str) -> dict:
        headers = {"Accept": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        status, corpo = self.transporte(f"{self.base_url}/{caminho.lstrip('/')}", headers)
        if status == 429:
            raise RuntimeError("rate limit atingido (429): aplique backoff e tente depois")
        if status >= 400:
            raise RuntimeError(f"API respondeu {status}")
        return json.loads(corpo.decode("utf-8"))
