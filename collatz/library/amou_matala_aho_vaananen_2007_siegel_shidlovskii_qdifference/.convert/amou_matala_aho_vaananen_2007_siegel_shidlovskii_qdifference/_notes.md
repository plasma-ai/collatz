## 2026-09-29T08:06Z display-delimiter check after the repair: one display closed with a single "$" on page 15; restored its closing "$$"

canonical after: sha256 66ad22028d26b12c2c11e24dfcff9ebfd9aefedeba6e27afff029ff4d283f916

- Page 15 (printed page 323), display (7.2): the repair closed the display with a single "$" after "\nu\geq s," so the file carried 329 "$$" delimiters and every later display rendered in the wrong math mode; the page shows (7.2) as a displayed equation ending at "ν ≥ s," at the foot of the page, with prose ("where b̄_ν = 0̄ for all ν > u") resuming on page 16. The display-delimiter check restored the closing "$$" (330 delimiters, all paired).
