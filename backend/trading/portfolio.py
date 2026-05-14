import yfinance as yf
from backend.database.db import SessionLocal
from backend.database.models import Holding, Transaction, Order, Watchlist

db = SessionLocal()

INITIAL_CASH = 1000000

def get_portfolio():
    holdings = db.query(Holding).all()
    result = []
    invested_amount = 0
    
    for holding in holdings:
        invested_amount += (holding.quantity * holding.buy_price)
        result.append({
            "symbol": holding.symbol,
            "quantity": holding.quantity,
            "buy_price": holding.buy_price
        })
        
    available_cash = INITIAL_CASH - invested_amount
    return {
        "cash": round(available_cash, 2),
        "holdings": result
    }

def buy_stock(symbol, quantity):
    quantity = int(quantity)
    stock = yf.Ticker(symbol)
    data = stock.history(period="1d")
    latest_price = round(data["Close"].iloc[-1], 2)
    
    existing_holding = db.query(Holding).filter(Holding.symbol == symbol).first()
    
    if existing_holding:
        total_qty = existing_holding.quantity + quantity
        avg_price = ((existing_holding.buy_price * existing_holding.quantity) + 
                     (latest_price * quantity)) / total_qty
        
        existing_holding.quantity = total_qty
        existing_holding.buy_price = round(avg_price, 2)
    else:
        new_holding = Holding(
            symbol=symbol,
            quantity=quantity,
            buy_price=latest_price
        )
        db.add(new_holding)
        
    new_transaction = Transaction(
        symbol=symbol,
        action="BUY",
        quantity=quantity,
        price=latest_price
    )
    db.add(new_transaction)
    
    new_order = Order(
        symbol=symbol,
        side="BUY",
        quantity=quantity,
        price=latest_price,
        status="EXECUTED"
    )
    db.add(new_order)
    db.commit()
    
    return {
        "message": f"Bought {quantity} shares of {symbol}",
        "buy_price": latest_price
    }   

def sell_stock(symbol, quantity):
    quantity = int(quantity)
    holding = db.query(Holding).filter(Holding.symbol == symbol).first()
    
    if not holding:
        return {"message": "Stock not found"}
        
    if holding.quantity < quantity:
        return {"message": "Insufficient quantity"}
        
    stock = yf.Ticker(symbol)
    data = stock.history(period="1d")
    current_price = round(data["Close"].iloc[-1], 2)
    
    profit = (current_price - holding.buy_price) * quantity
    holding.quantity -= quantity
    
    if holding.quantity == 0:
        db.delete(holding)
        
    new_transaction = Transaction(
        symbol=symbol,
        action="SELL",
        quantity=quantity,
        price=current_price
    )
    db.add(new_transaction)
    
    new_order = Order(
        symbol=symbol,
        side="SELL",
        quantity=quantity,
        price=current_price,
        status="EXECUTED"
    )
    db.add(new_order)
    db.commit()
    
    return {
        "message": f"Sold {quantity} shares of {symbol}",
        "sell_price": current_price,
        "profit": round(profit, 2)
    }

def get_history():
    transactions = db.query(Transaction).all()
    result = []
    
    for txn in transactions:
        result.append({
            "symbol": txn.symbol,
            "action": txn.action,
            "quantity": txn.quantity,
            "price": txn.price
        })
    return result

def get_mtm():
    holdings = db.query(Holding).all()
    positions = []
    total_profit = 0
    total_value = 0
    
    for holding in holdings:
        stock = yf.Ticker(holding.symbol)
        data = stock.history(period="1d")
        current_price = round(data["Close"].iloc[-1], 2)
        
        market_value = current_price * holding.quantity
        profit = (current_price - holding.buy_price) * holding.quantity
        
        total_profit += profit
        total_value += market_value
        
        positions.append({
            "symbol": holding.symbol,
            "buy_price": holding.buy_price,
            "current_price": current_price,
            "quantity": holding.quantity,
            "profit": round(profit, 2)
        })
        
    return {
        "total_value": round(total_value, 2),
        "total_profit": round(total_profit, 2),
        "positions": positions
    }   

def get_orderbook():
    orders = db.query(Order).all()
    result = []
    
    for order in orders:
        result.append({
            "symbol": order.symbol,
            "side": order.side,
            "quantity": order.quantity,
            "price": order.price,
            "status": order.status
        })
    return result

def get_positions():
    holdings = db.query(Holding).all()
    result = []
    
    for holding in holdings:
        stock = yf.Ticker(holding.symbol)
        data = stock.history(period="1d")
        current_price = round(data["Close"].iloc[-1], 2)
        
        unrealized_pnl = (current_price - holding.buy_price) * holding.quantity
        result.append({
            "symbol": holding.symbol,
            "quantity": holding.quantity,
            "avg_price": holding.buy_price,
            "current_price": current_price,
            "unrealized_pnl": round(unrealized_pnl, 2)
        })
    return result

def add_to_watchlist(symbol):
    existing = db.query(Watchlist).filter(Watchlist.symbol == symbol).first()
    
    if existing:
        return {"message": "Already in watchlist"}
        
    item = Watchlist(symbol=symbol)
    db.add(item)
    db.commit()
    
    return {"message": f"{symbol} added to watchlist"}

def get_watchlist():
    items = db.query(Watchlist).all()
    result = []
    
    for item in items:
        result.append({"symbol": item.symbol})
    return result