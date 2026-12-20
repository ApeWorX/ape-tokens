import pytest
from ape.contracts import ContractInstance
from eth_pydantic_types import HexBytes

from ape_tokens import tokens


def test_tokens():
    assert tokens is not None

    # Show is the same
    from ape_tokens import tokens as tokens2

    assert id(tokens2) == id(tokens)


def test_immutable():
    # Test if we are able to access tokens as `ContractInstance` objects
    # NOTE: Also checks our Ape config loading feature
    usdc = tokens["USDC"]
    assert isinstance(usdc, ContractInstance)
    # NOTE: Canonical address of USDC on Ethereum Mainnet
    assert usdc.address == "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"

    # Test our "immutable" call logic doesn't break things
    # NOTE: the `name` is actually incorrect w/ `CoinGecko` tokenlist
    assert usdc.symbol() == "USDC"
    assert usdc.decimals() == 6
    assert usdc.decimals(decode=False) == HexBytes(
        "0x0000000000000000000000000000000000000000000000000000000000000006"
    )


def test_getattr():
    assert tokens["USDC"] == tokens.USDC


def test_iter():
    assert len(tokens) > 0
    assert next(iter(tokens))


@pytest.mark.parametrize("bad_value", ["hello LINK", "NaN LINK", "Infinity LINK", " LINK"])
def test_token_amount_converter_rejects_non_finite_or_invalid_amount(mocker, bad_value):
    from ape_tokens.converters import TokenAmountConverter

    converter = object.__new__(TokenAmountConverter)
    mocker.patch.object(
        converter, "get_tokens", return_value=iter([mocker.MagicMock(symbol="LINK")])
    )
    assert converter.is_convertible(bad_value) is False
