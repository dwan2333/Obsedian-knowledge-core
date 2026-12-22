# Clearing Houses

When you buy a futures contract on Webull, three different firms handle it. Your **broker** takes the order and holds your money. The **exchange** matches it with a seller. The **clearing house** then steps between you and that seller and guarantees that both sides get paid. The clearing house never sells you a contract and never bets on the price.

> [!info] The Mental Model
> The exchange is the marketplace; the clearing house is the guarantor in the middle of every deal. Once two orders match, it becomes the seller to the buyer and the buyer to the seller. Its own position is always zero: whatever one side loses, it collects and hands to the other. It earns a fee on every contract, and it can only lose money if a firm fails to pay.

---

## Who Does What in a Webull Futures Trade

| Role                                          | Who                                                 | What it does                                                                                       |
| --------------------------------------------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| **Your broker** (futures commission merchant) | Webull Futures LLC, registered with the CFTC        | Takes your order, holds your margin, credits your gains and losses each day                        |
| **Exchange**                                  | CME Group's four exchanges: CME, CBOT, NYMEX, COMEX | Runs the order book (CME Globex), where buy and sell orders meet                                   |
| **Clearing house**                            | CME Clearing                                        | Stands between buyer and seller after every match, collects margin, settles gains and losses daily |
| **Market makers**                             | Trading firms and banks                             | Keep bids and offers in the book; they take real positions and earn the spread                     |
| **Regulators**                                | The CFTC (government) and the NFA (industry body)   | Oversight and rules                                                                                |

- **CME and CBOT are the same group.** The Chicago Board of Trade joined CME Group in 2007, and NYMEX and COMEX in 2008. All four clear through **CME Clearing**: E-mini S&P 500 (CME), Treasury bond and note futures, corn, soybeans and wheat (CBOT), crude oil (NYMEX), gold and silver (COMEX).
- **Firms, not people, are its members.** You never deal with CME Clearing directly. Your margin goes to Webull's futures arm, which either is a clearing member itself or passes the trade to one. Webull's pages don't say which; either way the trade ends at CME Clearing.
- **Other products clear elsewhere.** Webull's new perpetual futures (US rollout in November 2026) trade on KalshiEX and clear through Kalshi Klear. Stock options clear through the Options Clearing Corporation (OCC).

---

## Where the Contracts Come From

There is no stock of contracts waiting to be handed out. A futures contract is **created** when a buyer and a seller agree on a price. If you buy 100 contracts, your order waits in the book until sellers (often market makers) take the other side of all 100. If nobody sells at your price, nothing happens. The number of open contracts, the **open interest**, grows whenever two new positions meet and shrinks when both sides close.

---

## What the Clearing House Does After a Match

![How one futures trade goes through the exchange and the clearing house](<Clearing House Flow.png>)

1. **It steps in between (novation).** Your contract with the seller is replaced by two contracts: the clearing house sells to you and buys from them. Neither of you depends on the other any more.
2. **It keeps a matched book.** It is long exactly as many contracts as it is short, so a price move can't make it win or lose.
3. **It collects margin.** Every clearing member posts initial margin for its customers' positions, sized to cover a bad day's move.
4. **It settles every day.** It marks each position to the settlement price and moves money from losers to winners: twice a day for most CME futures. In the diagram, the seller pays 500 dollars and you receive the same 500.

---

## Closing a Position

Closing goes through the same two steps as opening:

1. **The exchange matches the closing order.** If you are short 10 contracts, you close by buying 10. That buy order goes into the order book like any other and matches whoever is selling at that moment, through any broker. It is almost never the trader you first sold to.
2. **The clearing house nets it out.** Your new long 10 cancels your short 10 on its books, so your position is zero and the last day's gain or loss is settled.

This works only because of novation: your contract is with the clearing house, not with the original buyer, so any seller can take you out of it. With a forward you would have to go back to the same counterparty and agree to cancel ([Derivatives Market](<Derivatives Market.md>)).

**Example.** Short 10 E-mini S&P contracts at 6,000, then buy 10 at 5,950 to close: $(6000 - 5950) \times 50 \times 10 =$ &#36;25,000 gained, most of it already credited day by day. The trader who bought your 10 keeps their position, still facing the clearing house. Open interest falls by 10 if the seller you bought from was also closing, and stays the same if they were opening a new short.

---

## Where Its Money Comes From

**Fees, not trading.** In 2025 CME Group earned &#36;6.52 billion of revenue:

| Source | 2025 | Share |
|---|---|---|
| Clearing and transaction fees | &#36;5.28 billion | 81% |
| Market data | &#36;0.80 billion | 12% |
| Other | &#36;0.44 billion | 7% |

The fees averaged about **&#36;0.70 per contract** across 7.06 billion contracts traded. The margin it holds is not income: on March 31, 2026, CME held &#36;144.3 billion of members' cash at the Federal Reserve Bank of Chicago, money it owes back.

**How the fee is charged.** It is a flat fee **per contract, per side, each time a contract trades**: the buyer and the seller each pay it, on the opening trade and again on the closing trade. It doesn't depend on the contract's value, on how many traders your order is split across, or on how long you hold it; nothing is charged for positions sitting on its books. At CME the exchange and the clearing house are one company (CME Clearing is a division of Chicago Mercantile Exchange Inc.), so it is **one combined fee**. The platform doesn't absorb it: you pay it on top of the commission, and your broker passes it up the chain. Clearing members pay lower rates than customers.

| Charge per contract, per side | Paid to | Size |
|---|---|---|
| Commission | Webull | listed from &#36;0.25 (Micro), &#36;0.70 (Mini, such as the E-mini S&P 500) and &#36;1.25 (regular size) on Webull's futures page |
| Exchange and clearing fee | CME Group, passed through by Webull | about &#36;1.38 for an E-mini S&P 500, about &#36;0.32 for a Micro (non-member rates, 2024 trader-forum figures; CME's fee schedule has the current ones) |
| Regulatory fee | NFA | &#36;0.02 |

**Worked example: 100 E-mini S&P 500 contracts.** You buy 100. The exchange fills 10 at once from one seller; the other 90 wait in the book until more sellers arrive, possibly at other prices. Fees are charged only on contracts that fill, however many sellers they come from (amounts in dollars):

| | Webull | CME | NFA | Total |
|---|---|---|---|---|
| First 10 filled | 7.00 | 13.80 | 0.20 | 21.00 |
| All 100 filled (opening) | 70.00 | 138.00 | 2.00 | 210.00 |
| Selling 100 to close | 70.00 | 138.00 | 2.00 | 210.00 |
| **Round trip** | **140.00** | **276.00** | **4.00** | **420.00** |

The sellers pay the same CME fee on their side, so CME collects about 2 × &#36;1.38 for every contract traded. Margin is not a fee: it comes back when you close, plus or minus your gains and losses. For scale, 100 E-minis at 6,000 control $100 \times 50 \times 6000 =$ &#36;30 million of the S&P 500. The "free CME market data" Webull shows you is licensed from CME too: market data is CME's second income source.

---

## When It Can Lose: the Default Waterfall

The clearing house loses money only if a member firm can't cover its losses. The losses are then absorbed in this order:

1. The defaulting firm's own margin.
2. That firm's contribution to the **guaranty fund**.
3. **CME's own money**: &#36;100 million for futures and options (&#36;150 million for interest-rate swaps), used before anyone else's.
4. The other members' guaranty-fund contributions, sized to survive the failure of the **two largest members** at once ("Cover 2").
5. **Assessments**: extra payments demanded from the surviving members.

Daily settlement keeps each layer small: a firm can fall behind by at most about a day's move before its margin is called.

**What counts as a default.** A clearing member defaults when it misses a settlement or margin payment by the deadline, or goes insolvent. The clearing house then takes control of its positions: customer accounts are moved to healthy brokers, and the firm's own positions are hedged and auctioned off. The loss is whatever closing them out costs beyond the firm's resources.

**The failed firm still owes the money.** Its margin and guaranty-fund deposit are used first because they are already pledged. If CME's or other members' money has to be used, the clearing house has a claim against the failed firm for it, but a firm that defaults usually has little left, which is why the waterfall exists.

**The same chain sits under you:** you → Webull Futures → its clearing member (if Webull isn't one) → CME Clearing. Each link must pay the next in full and on time, whatever its own customers do. If your account goes negative, Webull pays the clearing side anyway, closes your positions, and you owe Webull the deficit.

| When | What happened | Who paid |
|---|---|---|
| April 20, 2020 | WTI crude oil futures settled at −37.63 dollars a barrel; Interactive Brokers customers lost more than they had deposited | The broker: Interactive Brokers booked a loss of about &#36;104 million, partly compensating customers because its system couldn't handle negative prices |
| September 2018 | Einar Aas, a Nordic power trader who was his own clearing member at Nasdaq Clearing, couldn't meet a margin call | After his collateral: Nasdaq's own €7 million, then €107 million of the other members' €166 million default fund, which they refilled within a week |

---

## Stocks and Options Have Clearing Houses Too

Every US exchange-traded market has a central clearing house doing the same job as CME Clearing: it steps in between buyer and seller, guarantees the trade, nets each member's trades, and collects margin. Each market has its own.

| | Futures | Stocks | Listed options |
|---|---|---|---|
| **Clearing house** | CME Clearing, for CME products | **NSCC** (National Securities Clearing Corporation), part of DTCC | **OCC** (Options Clearing Corporation), one for all of the roughly 18 US options exchanges |
| **Where the asset sits** | Nothing to hold: positions are entries at the clearing house | Shares sit at **DTC** (Depository Trust Company, also part of DTCC), registered to its nominee Cede & Co.; your broker's books record which are yours | Nothing to hold: OCC issues every listed option and is the seller to every buyer and the buyer to every seller |
| **Settlement** | Gains and losses paid in cash every day (twice a day at CME) | Shares for cash one business day after the trade (T+1, since May 2024) | Buyer pays the premium in full the next business day; option sellers post margin, re-marked daily |
| **Trades it covers** | Those on CME's exchanges | On exchanges *and* off them: a wholesaler's fill of a retail order still settles through NSCC | Those on every US options exchange |

**Who keeps which records:**
1. Your broker keeps your account: which shares and contracts are yours.
2. Its clearing firm (the broker itself, if it is self-clearing) is the clearing house member that answers for all its customers' trades.
3. The clearing house nets every member's trades, guarantees them and settles them.
4. For stocks, DTC moves the shares between members by book entry; no certificates change hands.

> [!example] The DocuSign call, after the trade
> Once your buy order is filled by a market maker, your call is a contract with OCC, not with the market maker. If you exercise it, OCC assigns the exercise at random to a clearing member that is short that same option, and that member assigns it to one of its customers. The shares then change hands through NSCC and DTC.

> [!example] When the guarantee bites: Robinhood, 28 January 2021
> Robinhood's customers had piled into GameStop and other meme stocks whose trades hadn't yet settled. NSCC raised the deposit Robinhood had to post to about &#36;3.7 billion, later cut to about &#36;1.4 billion, to cover the risk that those trades might fail. Robinhood restricted buying of those stocks that day. It is the same chain as in the default waterfall above: the clearing house protects itself by demanding collateral from its member, and the member passes the pressure on to its customers.

---

## Clearing House vs Market Maker

| | Clearing house | Market maker |
|---|---|---|
| Takes a side of your trade? | Both sides at once, so no net position | Yes, one side |
| Earns from | Fees per contract | The bid-ask spread and its positions |
| Its risk | A member failing to pay | Price moves |
| Example | CME Clearing | Trading firms and bank desks |

---

## Related Notes

- **[Derivatives Market](<Derivatives Market.md>)**: futures, forwards and options, and why exchange trades are guaranteed.
- **[Over-the-Counter Market](<Over-the-Counter Market.md>)**: trades with no clearing house in the middle.
- **[SOFR Future](<SOFR Future.md>)**: a CME interest-rate future cleared this way.

## Sources

- [Webull, Futures trading](https://www.webull.com/futures-trading) and [FCM disclosures](https://www.webull.com/fcm-disclosures) (Webull Futures LLC as the FCM)
- [PR Newswire, "Webull Puts a Date on Perpetual Futures"](https://www.prnewswire.com/news-releases/webull-puts-a-date-on-perpetual-futures-us-rollout-begins-in-november-302914044.html) (KalshiEX and Kalshi Klear)
- [CME Group, full-year 2025 results](https://www.cmegroup.com/media-room/press-releases/2026/2/04/cme_group_inc_reportsfourthconsecutiveyearofrecordannualrevenuea.html) and [2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1156375/000115637526000009/cme-20251231.htm) (revenue, fees per contract)
- [CME Group, Form 10-Q, Q1 2026](https://www.sec.gov/Archives/edgar/data/0001156375/000115637526000020/cme-20260331.htm) (cash at the Federal Reserve Bank of Chicago)
- [CME Group, Financial Safeguards](https://www.cmegroup.com/clearing/risk-management/financial-safeguards.html) and ["CME Clearing Financial Safeguards Waterfalls"](https://cmegroup.com/education/articles-and-reports/cme-clearing-financial-safeguards-waterfalls.html) (waterfall order, CME's contribution, Cover 2)
- [CME Group, "CME Clearing Risk Management and Financial Safeguards"](https://www.cmegroup.com/education/files/cme-clearing-risk-management-and-financial-safeguards.pdf) (buyer to every seller, matched book)
- [Reserve Bank of Australia, Assessment of CME, Appendix B](https://www.rba.gov.au/payments-and-infrastructure/financial-market-infrastructure/clearing-and-settlement-facilities/assessments/chicago-mercantile-exchange/2017/appendix-b.html) (novation; variation margin twice a day for base products)
- [CME Group, fee schedule (October 1, 2026)](https://www.cmegroup.com/company/files/cme-fee-schedule-2026-10-01.pdf) (fees per side per contract); [NexusFi, futures exchange fees](https://nexusfi.com/a/exchanges/futures-exchange-fees) (2024 non-member ES and MES rates); [Robinhood, "Before trading a futures contract"](https://robinhood.com/us/en/support/articles/before-trading-a-futures-contract) (NFA fee)
- [Interactive Brokers, Form 10-K 2020](https://www.sec.gov/Archives/edgar/data/1381197/000138119721000008/ibkr-20201231x10k.htm) and [CFTC release 8432-21](https://www.cftc.gov/PressRoom/PressReleases/8432-21) (the April 2020 negative oil price)
- [BIS, "Two defaults at CCPs, 10 years apart"](https://bis.org/publ/qtrpdf/r_qt1812x.htm) and [Reuters via Business Standard, "Nordic power trader's loss costs Nasdaq and members 114 million euros"](https://www.business-standard.com/amp/article/reuters/nordic-power-trader-s-loss-costs-nasdaq-and-members-114-million-euros-118091301033_1.html) (the 2018 Nasdaq Clearing default)
