import MetaTrader5 as mt5
import pandas as pd
import numpy as np # numpy makes it easy to compute for large, multi-dimensional arrays and matrices

# Initialize MT5
mt5.initialize()
#Prepares mt5 API for use allowing retrieval of market data, account info, and execute trades

# Function to fetch historical data for a given symbol, timeframe and number of bars
def fetch_data(symbol, timeframe, num_bars):
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, num_bars)
    data = pd.DataFrame(rates)
    data['time'] = pd.to_datetime(data['time'], unit='s')
    return data

# Function to calculate moving averages
# It creates a rolling window of 10 or 20 periods
def calculate_moving_averages(data):
    data['SMA_10'] = data['close'].rolling(window=10).mean() 
    # .mean() calculate mean value for each window
    data['SMA_20'] = data['close'].rolling(window=20).mean()
    return data

# Function to define trading signals
def define_signals(data):
    data['Signal'] = np.where(data['SMA_20'] > data['SMA_10'], 'Sell', 'Buy')
    return data
#np.whre creates a new column Signal with Sell or Buy as the values
# It also checks if the 20 period is greater than the 10-periosd
 
# Function to execute trades
def execute_trade(signal, symbol, lot_size):
    if signal == 'Sell':
        mt5.order_send(symbol, mt5.ORDER_TYPE_BUY, lot_size, tp=5, sl=2) #this sends a sell order to mt5
    elif signal == 'Buy':
        mt5.order_send(symbol, mt5.ORDER_TYPE_SELL, lot_size, tp=5, sl=2) #this sends a buy order to mt5

# Function to apply linear algebra concepts
def apply_linear_algebra(data):



    #The diff() function calculates the difference between consecutive closing prices in the close column.
    price_changes = data['close'].diff().dropna()
    #drop.na() removes all NaN values


    # Extract two vectors of price changes:
    # - The first 10 price changes (vector_a)
    # - The next 10 price changes (vector_b)
    # Both vectors are in 10 dimensions
    vector_a = price_changes.values[:10]  
    vector_b = price_changes.values[10:20]


     # Compute the dot product of the two vectors:
    # - The dot product is the sum of the products of corresponding elements in the two vectors.
    # - It gives a single number that can indicate the relationship between the two vectors.
    dot_product = np.dot(vector_a, vector_b)
        # Return the computed dot product
    return dot_product

# Function to process a symbol
def process_symbol(symbol, timeframe, num_bars, lot_size):
    data = fetch_data(symbol, timeframe, num_bars)
    data = calculate_moving_averages(data)
    data = define_signals(data)
    
    dot_product = apply_linear_algebra(data)
    print(f"Dot Product of price changes for {symbol}: {dot_product}")
    
    latest_signal = data['Signal'].iloc[-1]
    execute_trade(latest_signal, symbol, lot_size)
    
    latest_signal = data['Signal'].iloc[-1]
    latest_price = data['close'].iloc[-1]
    print(f"Latest Signal for {symbol}: {latest_signal}")
    print(f"Latest Price for {symbol}: {latest_price}")

# Function to start the bot
def start_bot():
    symbols = ["EURUSD", "USDJPY"]
    timeframe = mt5.TIMEFRAME_M1  # 1-minute timeframe
    num_bars = 1000
    lot_size = 0.01
    
    for symbol in symbols:
        process_symbol(symbol, timeframe, num_bars, lot_size)

# Start the bot
start_bot()

# Comments to explain to a 10-year-old:
# 1. We start by connecting to the trading platform (MT5).
# 2. We choose two currency pairs (like EURUSD and USDJPY) and get their price data.
# 3. We calculate two averages of the prices for each pair: one over 10 periods and one over 20 periods.
# 4. If the 20-period average is higher than the 10-period average, we decide to sell. Otherwise, we buy.
# 5. We use a math trick called the dot product to see how price changes are related.
# 6. Finally, we make a trade based on the latest signal with a lot size of 0.01, a take profit of 5 pips, and a stop loss of 2 pips.
# 7. We display the latest signal and price for each currency pair in the console.