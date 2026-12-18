"""Week 1 tools: functions our agent can call instead of guessing."""
import yfinance as yf
from langchain_core.tools import tool


@tool
def get_price(ticker: str) -> dict:
    """Get the latest closing price and 1-month % change for an NSE stock.
    Use tickers like 'TCS.NS' or 'INFY.NS'."""
    hist = yf.Ticker(ticker).history(period="1mo")
    if hist.empty:
        return {"error": f"No data for {ticker}. Did you add .NS?"}
    last = float(hist["Close"].iloc[-1])
    first = float(hist["Close"].iloc[0])
    return {
        "ticker": ticker,
        "last_close": round(last, 2),
        "change_1m_pct": round((last / first - 1) * 100, 2),
    }


@tool
def get_ratios(ticker: str) -> dict: 
    """Get key financial ratios for an NSE stock:
    P/E, net profit margin (%) and debt-to-equity ratio."""

    try:
        info = yf.Ticker(ticker).info

        pe = info.get("trailingPE")
        profit_margin = info.get("profitMargins")
        debt_to_equity = info.get("debtToEquity")

        return {
            "ticker": ticker,
            "pe_ratio": round(pe, 2) if pe is not None else None,
            "profit_margin_pct": round(profit_margin * 100, 2)
                if profit_margin is not None else None,
            "debt_to_equity": round(debt_to_equity / 100, 2)
                if debt_to_equity is not None else None
        }

    except Exception as e:
        return {
            "ticker": ticker,
            "error": str(e)
        }


TOOLS = [get_price, get_ratios]
