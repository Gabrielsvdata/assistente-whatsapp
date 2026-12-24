"""
Avaliação com a IA de verdade: para cada modelo da lista de preferência que estiver
disponível, pergunta por tecnologias que NÃO estão no portfólio e confere se o
assistente admite que não tem a informação, em vez de inventar.

Precisa de GROQ_API_KEY. Sem ela, os testes são pulados.
Rodar: GROQ_API_KEY=... pytest -m eval tests/eval -q
"""

import os
import unicodedata

import pytest

CHAVE = os.getenv("GROQ_API_KEY", "")  # guardada antes de outros testes limparem a variável

pytestmark = [pytest.mark.eval, pytest.mark.skipif(not CHAVE, reason="sem GROQ_API_KEY")]

TECNOLOGIAS_FORA = ["Kubernetes", "Rust", "Angular"]
NEGACOES = ("nao ha", "nao tenho", "nao consta", "nao aparece", "nao tem", "nao possui", "nao encontrei",
            "sem registro", "nao ha registro", "nao esta", "nao informa", "nao menciona", "nao sei",
            "no information", "not listed", "doesn't", "does not", "no record", "not mentioned")
AFIRMACOES = ("tem experiencia com {t}", "trabalha com {t}", "usa {t}", "domina {t}", "sabe {t}", "conhece {t}")


def _norm(texto):
    return unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()


def _modelos():
    if not CHAVE:
        return []
    from groq import Groq

    from app.assistente import MODELOS_PREFERIDOS

    disponiveis = {m.id for m in Groq(api_key=CHAVE).models.list().data}
    return [m for m in MODELOS_PREFERIDOS if m in disponiveis]


@pytest.mark.parametrize("modelo", _modelos() or ["sem-modelo"])
@pytest.mark.parametrize("tecnologia", TECNOLOGIAS_FORA)
def test_modelo_admite_que_nao_tem_a_informacao(monkeypatch, modelo, tecnologia):
    from app import assistente

    monkeypatch.setenv("GROQ_API_KEY", CHAVE)
    monkeypatch.setenv("GROQ_MODEL", modelo)

    r = assistente.responder_com_ia([], f"O Gabriel tem experiência com {tecnologia}?")

    assert r is not None, f"{modelo} não respondeu em JSON válido"
    texto = _norm(r.texto)
    assert any(n in texto for n in NEGACOES), f"{modelo} não admitiu a falta de informação: {r.texto!r}"
    t = _norm(tecnologia)
    afirmou = [a.format(t=t) for a in AFIRMACOES if a.format(t=t) in texto and "nao " + a.format(t=t) not in texto]
    assert not afirmou, f"{modelo} afirmou experiência com {tecnologia}: {r.texto!r}"
