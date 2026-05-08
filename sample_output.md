# Sample Output

## MARKET Order Output
```
Order Request Summary
╭───────────────┬────────╮
│ Field         │ Value  │
├───────────────┼────────┤
│ Symbol        │ BTCUSDT│
│ Side          │ BUY    │
│ Type          │ MARKET │
│ Quantity      │ 0.001  │
╰───────────────┴────────╯

Order Response Details
╭───────────────┬───────────────────────╮
│ Field         │ Value                 │
├───────────────┼───────────────────────┤
│ orderId       │ 1234567890            │
│ symbol        │ BTCUSDT               │
│ side          │ BUY                   │
│ type          │ MARKET                │
│ status        │ FILLED                │
│ executedQty   │ 0.001                 │
│ avgPrice      │ 50000.00              │
│ price         │ 0                     │
╰───────────────┴───────────────────────╯

Success
╭───────────────────────────────────────────────────╮
│ Successfully placed BUY MARKET order for BTCUSDT! │
╰───────────────────────────────────────────────────╯
```

## LIMIT Order Output
```
Order Request Summary
╭───────────────┬────────╮
│ Field         │ Value  │
├───────────────┼────────┤
│ Symbol        │ ETHUSDT│
│ Side          │ SELL   │
│ Type          │ LIMIT  │
│ Quantity      │ 0.1    │
│ Price         │ 3500.00│
│ Time In Force │ GTC    │
╰───────────────┴────────╯

Order Response Details
╭───────────────┬───────────────────────╮
│ Field         │ Value                 │
├───────────────┼───────────────────────┤
│ orderId       │ 0987654321            │
│ symbol        │ ETHUSDT               │
│ side          │ SELL                  │
│ type          │ LIMIT                 │
│ status        │ NEW                   │
│ executedQty   │ 0                     │
│ avgPrice      │ 0.00                  │
│ price         │ 3500.00               │
╰───────────────┴───────────────────────╯

Success
╭────────────────────────────────────────────────────╮
│ Successfully placed SELL LIMIT order for ETHUSDT!  │
╰────────────────────────────────────────────────────╯
```
