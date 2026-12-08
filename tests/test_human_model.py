"""human_model.harpia: CharacterBody, one individual's declaration."""

import pytest

import mocap_contracts as mc
from mocap_contracts import ContractError, from_json, to_json


def body():
    b = mc.CharacterBody(id="c1", name="Neutral", sex="male")
    b.parameters.add(name="height", value=0.5)
    b.ancestry.add(name="caucasian", value=1.0)
    b.assets.add(kind="teeth", path="teeth/teeth_base/teeth_base.mhclo")
    return b


def test_round_trip():
    back = from_json(mc.CharacterBody, to_json(body()))
    assert back.sex == "male" and back.parameters[0].name == "height"
    assert back.assets[0].kind == "teeth"


def test_sex_is_required():
    with pytest.raises(ContractError):
        from_json(mc.CharacterBody, '{"id": "c1", "name": "n"}')


def test_unknown_field_is_refused():
    with pytest.raises(ContractError):
        from_json(mc.CharacterBody, '{"id": "c1", "name": "n", "sex": "male", "shoe_size": 42}')
