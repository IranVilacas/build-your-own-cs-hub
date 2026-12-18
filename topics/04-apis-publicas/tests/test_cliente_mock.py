import json

import pytest

from cliente_mock import ClienteAPI


def transporte_falso(status=200, payload=None, captura=None):
    def _transporte(url, headers):
        if captura is not None:
            captura.update(url=url, headers=headers)
        return status, json.dumps(payload or {}).encode("utf-8")
    return _transporte


def test_get_json_com_mock_sem_rede():
    captura = {}
    cliente = ClienteAPI("https://api.exemplo.dev", api_key="chave-de-teste",
                         transporte=transporte_falso(payload={"ok": True}, captura=captura))
    assert cliente.get_json("/status") == {"ok": True}
    assert captura["url"] == "https://api.exemplo.dev/status"
    assert captura["headers"]["Authorization"] == "Bearer chave-de-teste"


def test_rate_limit_vira_erro_claro():
    cliente = ClienteAPI("https://api.exemplo.dev", transporte=transporte_falso(status=429))
    with pytest.raises(RuntimeError, match="rate limit"):
        cliente.get_json("/status")
