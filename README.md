# Tiny checkers engine (4 KB Python)

Original bitboard alpha-beta engine for the make.fun tiny-checkers bounty.

- Search: iterative deepening on a fixed node budget (22,000 nodes/move,
  max depth 14), transposition table, killer/history move ordering,
  capture quiescence, principal-variation search. No clock, no randomness:
  the same position always gets the same move.
- Evaluation: man 100, king 130, piece-square terms for advance, centre,
  back-rank guard and king centralisation (shape as published in the
  make.fun kit's house engine, MIT), a trade term on material, and a
  mobility term (own legal moves, tuned by self-play).
- Protocol: talks to the house env at `MAKEFUN_ENV_URL` only
  (`POST /game`, `POST /move`); standard library only; `main.py` is the
  whole engine (4,089 bytes).

The house baseline checkers-lite (ljiang9, MIT) was used only as a
reference for what to beat (fixed depth 7, man 100, king 300, rank bonus);
no code was copied from it. The env protocol loop follows the kit
starter (MIT). Local practice trials (server.mjs, no Docker): v1 Elo 956,
v2 1121, v3 1180 on practice trial-0.
