# Smart contracts and on-chain code

Read when code touches Ethereum-style chains, token amounts, AMMs, or software that signs transactions. Defensive engineering only: no trading advice, no attacks on live contracts, and moving funds is always the user's own action.

## Contracts

- Checks, effects, interactions, plus a reentrancy guard on anything that calls out.
- Prices never come from a pool's current balance. Use a robust oracle and check age, sign and decimals.
- Track balances inside the contract; donated tokens can skew shares. Protect the first deposit in a vault.
- Slippage limit and deadline come from the caller. Zero is not a default.
- Round against the user, multiply before dividing, and use a full-precision helper for large products.
- Safe transfer helpers; consider tokens that charge fees, rebase or call back.
- Admin powers behind a multisig and a delay, with events and a tested pause. Initializers run once.

## Amounts

- Read decimals per token and per chain. The same symbol can differ (6, 8 or 18), and bridged versions vary.
- Keep integers (`bigint`, `Decimal`) from end to end; convert only for display. If decimals cannot be read, stop; do not assume 18.

## Hashing in Node

`sha3-256` in Node's crypto is the NIST version and gives different output from Ethereum's Keccak-256. Use the hash from ethers or viem. Test with the known selector of `transfer(address,uint256)`: `0xa9059cbb`.

## Software that signs

- Model output and token names are untrusted. They may suggest, but code decides.
- Hard limits outside the model: allowed contracts and chains, per-transaction and daily caps, simulation before sending, and a stop switch that defaults to off.
- A separate wallet with little in it; keys in a hardware or managed signer, never in prompts, logs or the repo. Track nonces.

## Checks

`forge test` with fuzz and invariant tests, a fork test, Slither if installed, and tests that each attack above fails. Say clearly that this is not an audit; real funds need an independent one.
