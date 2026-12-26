from web3 import Web3

from settlement_ledger.chain.abi import SETTLEMENT_ABI


def get_web3(rpc_url: str) -> Web3:
    w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={"timeout": 30}))
    if not w3.is_connected():
        raise ConnectionError("Cannot connect to the RPC endpoint. Check RPC_URL.")
    return w3


def get_contract(w3: Web3, address: str):
    return w3.eth.contract(address=Web3.to_checksum_address(address), abi=SETTLEMENT_ABI)
