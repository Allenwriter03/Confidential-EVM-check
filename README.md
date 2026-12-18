# Which EVM chains offer confidential transactions for institutions?

Scripts, outputs and raw snapshots behind the article of the same name.

Article: https://medium.com/@allenwriter03/which-evm-chains-offer-confidential-transactions-for-institutions-e89bb90a98b2

All three runs are **read-only**: no wallet, no private key, nothing signed or sent. Python 3, standard library only.

## The runs

| Run | When (UTC) | What it reads | Pinned to | Files |
|---|---|---|---|---|
| 1 | 17 Dec 2026, 21:22 | Zama's wrapper registry, cUSDT/cUSDC supply and locked balances on Ethereum; Oasis Sapphire's calldata key and recent blocks | Ethereum block 26,652,722; Sapphire block 17,131,285 | 328 |
| 2 | 18 Dec 2026, 02:28 | Latest cUSDT, cUSDC and USDT transfers (Blockscout); latest 100 Sapphire contract calls (Oasis Nexus) | Explorer reads, not block-pinned; each read records its time range | 6 |
| 3 | 18 Dec 2026, 03:11 | Rayls Enygma Public testnet pilot: all 860 EnygmaRelay transactions, the full record of my shielded payment and of my public control payment, Enygma vault balances | Rayls testnet (chain ID 7295799) block 29,045,957 | 31 |

Run 1's eth_getLogs calls were refused by the public RPC (HTTP 403). Run 2 reads the same transfers from Blockscout instead.

## Main results

- **Zama (run 1):** the registry lists cUSDT and cUSDC; `confidentialTotalSupply()` returns an encrypted handle; 3,927,735.70 USDT and 2,824,838.47 USDC sit publicly in the wrappers.
- **Zama (run 2):** 100 of 100 recent cUSDT/cUSDC transfers show sender and receiver and no amount; 50 of 50 plain USDT transfers show the amount. Holders: 8,973 cUSDT, 2,405 cUSDC.
- **Oasis Sapphire:** the chain publishes a calldata encryption key (run 1); 21 of the latest 100 contract calls carried an encrypted envelope, 79 were plain (run 2).
- **Rayls Enygma Public, testnet pilot (run 3):** all 860 EnygmaRelay transactions (27 Nov – 17 Dec 2026) were sent by the relayer `0xa5f0…0ac8`. My two wallets appear 0 times in the full record of my shielded payment, and 24 and 8 times in my public control payment. Deposits into the shielded pool are public and were not part of the count. Vaults held 4,587.205368 USDr and 3,250,048.0153 RLS (test tokens).

## Check the files yourself

```
python verify_hashes.py
```

It recomputes the SHA-256 of every snapshot and compares it with the hash printed in that run's output file. Expected result: 328/328, 6/6 and 31/31, "ALL MATCH".

To rerun a script, copy it into an **empty** folder and run it there. New results will differ, because the chains have moved on.

## Folders

- `run1/`: `verify_confidential.py`, `output_confidential.txt`, `snapshot_confidential/`
- `run2/`: `verify_confidential_followup.py`, `output_confidential2.txt`, `snapshot_confidential2/`
- `run3/`: `verify_enygma_recheck.py`, `output_enygma3.txt`, `snapshot_enygma3/`
- `images/`: the two article images
- `verify_hashes.py`: the hash check

## Related

The earlier shielded and public test payments used in run 3 come from [How can a company let auditors see its on-chain payments but hide them from competitors?](https://medium.com/@allenwriter03/how-can-a-company-let-auditors-see-its-on-chain-payments-but-hide-them-from-competitors-9503b896311f) ([repo](https://github.com/Allenwriter03/Rayls-Enygma-auditor-check)).
