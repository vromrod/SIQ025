from pathlib import Path

import pytest
from pydantic import ValidationError

from siq025.modelo import Actividad, cargar


EJEMPLO = Path(__file__).parent.parent / "proyectos" / "ejemplo.yaml"


def test_carga_el_abastecimiento_del_ejemplo():
    proyecto = cargar(EJEMPLO)

    assert proyecto.abastecimiento is not None
    assert len(proyecto.abastecimiento.origenes) == 3
    assert len(proyecto.abastecimiento.destinos) == 5
    assert len(proyecto.abastecimiento.candidatos) == 6
    assert proyecto.abastecimiento.coste_transporte["P1"]["C1"] == 2


def test_la_duracion_de_una_actividad_no_puede_ser_negativa():
    with pytest.raises(ValidationError):
        Actividad(id="A", duracion=-1)
