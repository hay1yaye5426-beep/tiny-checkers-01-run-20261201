# Tiny checkers engine (4 KB Python)

A tiny English draughts (checkers) engine in a single 4,089-byte Python
file, built for the make.fun bounty "The strongest checkers engine in
4 KB of Python".

- Search: bitboard alpha-beta with iterative deepening on a fixed budget
  of 18,000 nodes/move (max depth 14), a transposition table, killer and
  history move ordering, capture quiescence, and principal-variation
  search. No clock, no randomness: the same position always gets the
  same move.
- Evaluation: man 100, king 130, piece-square terms for advance, centre,
  back-rank guard and king centralisation, a trade term on material, and
  a mobility term (own legal moves, tuned by self-play).
- Protocol: talks to the house env at `MAKEFUN_ENV_URL` only
  (`POST /game`, `POST /move`); standard library only; `main.py` is the
  whole engine.

The house baseline checkers-lite was used only as a reference for what to
beat (fixed depth 7); no code was copied from it. Local practice trials
with the kit server: v3 scored around 1,150-1,200 Elo.

## Running it

Set `MAKEFUN_ENV_URL` to the house env URL and run `python3 main.py`.
The engine plays game after game until the env reports the trial done;
it needs no arguments, no files besides itself, and no network access
other than the env.
