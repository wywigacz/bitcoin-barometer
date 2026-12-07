"""Changes to the Barometer that a reader should know about, with the reason for each one.

Newest first. Shown on the dashboard in the "How it works" section. Add an entry here with every change that alters
what the page shows or how the forecast is made. Routine data updates every 6 hours are not listed.
Each entry: (date, what changed, why)."""

CHANGES = [
    ("2026-12-07", "The trader journal shows prices in euros too",
     "The trader keeps its money in zloty and decides in zloty, so the change of currency does not affect any decision. "
     "That is why the journal was not reset: its entries are only ever added. Each entry now shows the price in PLN, EUR and USD, "
     "and the journal says how much the price changed in each currency."),
    ("2026-12-07", "A new section explains how the Barometer works",
     "The page had grown to many sections. Readers had no single place that explains in plain words how it works, "
     "what data it uses and what changed recently."),
    ("2026-12-07", "Prices are shown in euros",
     "Euro prices are easier to read for readers in Europe. The model still calculates in dollars, because the price history since 2011, "
     "the forecast log and the betting markets are all in dollars. Prices are converted with the daily European Central Bank rate."),
    ("2026-11-06", "One name everywhere: Bitcoin Barometer",
     "The project used several names (BTC Predictor, Barometr Bitcoina). One name is less confusing."),
    ("2026-11-05", "The whole project is in English, with new documentation",
     "The code is open source. English text and screenshots let more people read it, check it and reuse it."),
    ("2026-10-31", "A virtual trader with a public journal",
     "About every 6 hours it decides to buy, sell or wait, and writes down what it sees and why. "
     "Each decision can be checked later, so the experiment cannot quietly rewrite its past."),
    ("2026-10-31", "Our touch chances are compared with betting markets",
     "Polymarket and Kalshi let people bet real money on whether Bitcoin touches a price. "
     "That is an independent check of our numbers. So far the markets are more accurate than our model, and the page says so."),
    ("2026-10-31", "A separate test for direction, and taxes in the portfolio",
     "We tested once more whether the direction of the price can be predicted. It still cannot, so the page keeps saying 50/50. "
     "The portfolio results now also show the effect of the 19% Polish tax on crypto gains."),
    ("2026-10-31", "New history: Binance leverage and Deribit options",
     "Both archives go back several years. They let us test ideas about leverage and options on history instead of waiting a year for new data."),
    ("2026-10-30", "Price ranges depend on how nervous the market is",
     "In calm periods the old ranges for 90 and 180 days were too narrow, in nervous periods too wide. "
     "Ranges that take this into account were more accurate at 7, 30 and 90 days."),
    ("2026-10-30", "Fairer tests and a log of every method",
     "Some tests used too little data and showed weak results as certain. Now a test with too little data says “inconclusive”. "
     "Every method's forecast is logged daily, so it can be scored later."),
    ("2026-10-30", "Two data errors fixed",
     "One column of fund positions (CFTC) held Wikipedia page views by mistake. The price included the unfinished current day. "
     "Both errors made the signals and the 7-day forecast less accurate."),
    ("2026-10-30", "A virtual portfolio with an exam on the last two years",
     "It checks whether active buying and selling beats plain regular buying. The methods are chosen only on data before October 29, 2024, "
     "and then judged on the two years they never saw."),
    ("2026-10-29", "Options, chances of touching a price, and big players",
     "Option prices show how big swings traders expect. ETF flows, Strategy and Hyperliquid traders show what large investors do. "
     "Each idea was written down before testing, so a lucky result cannot pass as a discovery."),
    ("2026-10-29", "Wild-card signals: dollar liquidity, space weather and more",
     "Some ideas are unlikely to matter. We test them with the same strict rules, so the data decides and not a hunch."),
    ("2026-10-28", "Hundreds of world markets and a world events log since 2011",
     "Bitcoin often moves with stocks, the dollar and news. The scanner checks these links and shows what happened in the world on big price days."),
    ("2026-10-28", "Plain-language page that works like a phone app",
     "The first version was hard to read without a finance background. The page now has a summary, explanations, a glossary and tabs on a phone."),
    ("2026-10-28", "First version",
     "A forecast of the whole range of likely prices instead of one number, tested against history."),
]
