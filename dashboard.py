import streamlit as st
import yfinance as yf

# Set page configuration to wide mode for a better look
st.set_page_config(page_title="Market Analysis", layout="wide")

# Beautified Header
st.title("📈 Mukesh Jairath and Sons")
st.subheader("Intraday Market Analysis & Educational Tracker")
st.markdown("---") # Adds a horizontal line to separate the header

ticker = st.text_input("Enter Stock Symbol (e.g., BHEL.NS):", "BHEL.NS")

if ticker:
    stock = yf.Ticker(ticker)
    try:
        info = stock.info
        hist = stock.history(period="1y", interval="1d")
        
        if not hist.empty:
            last_day = hist.iloc[-1]
            high, low, close = last_day['High'], last_day['Low'], last_day['Close']
            
            # Pivot Point Calculation
            pp = (high + low + close) / 3
            s1 = (2 * pp) - high
            r1 = (2 * pp) - low
            
            # Use Columns for a clean layout
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Current Rate", f"₹{info.get('currentPrice', 'N/A')}")
            col2.metric("52W High", f"₹{info.get('fiftyTwoWeekHigh', 'N/A')}")
            col3.metric("52W Low", f"₹{info.get('fiftyTwoWeekLow', 'N/A')}")
            col4.metric("Volume", f"{last_day['Volume']:,}")
            
            # Trading Levels Section with clear coloring
            st.markdown("### 🎯 Ideal Trading Levels")
            st.info(f"**Ideal Purchase (Support S1):** ₹{s1:.2f} | **Ideal Sell (Resistance R1):** ₹{r1:.2f}")
            
            # Plotting with cleaner containers
            with st.container():
                st.subheader("Price Movement")
                st.line_chart(hist['Close'])
                
                st.subheader("Volume Trend")
                st.bar_chart(hist['Volume'])
                
        else:
            st.error("No data found for this symbol.")
    except Exception as e:
        st.error(f"Error: {e}")
