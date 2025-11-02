"""Business & Finance Calculators"""
from .base import BaseTool

class ProfitMarginCalculatorTool(BaseTool):
    async def execute(self, **params):
        revenue = float(params.get('revenue', 0))
        cost = float(params.get('cost', 0))
        profit = revenue - cost
        margin = (profit / revenue * 100) if revenue > 0 else 0
        return {"profit": profit, "margin_percent": round(margin, 2), "revenue": revenue, "cost": cost}

class BreakEvenAdvancedTool(BaseTool):
    async def execute(self, **params):
        fixed_costs = float(params.get('fixed_costs', 0))
        price = float(params.get('price_per_unit', 0))
        variable_cost = float(params.get('variable_cost_per_unit', 0))
        units = fixed_costs / (price - variable_cost) if price > variable_cost else 0
        return {"break_even_units": round(units, 2), "break_even_revenue": round(units * price, 2)}

class PaybackPeriodCalculatorTool(BaseTool):
    async def execute(self, **params):
        initial_investment = float(params.get('initial_investment', 0))
        annual_cash_flow = float(params.get('annual_cash_flow', 0))
        years = initial_investment / annual_cash_flow if annual_cash_flow > 0 else 0
        return {"payback_period_years": round(years, 2), "initial_investment": initial_investment}

class NPVCalculatorTool(BaseTool):
    async def execute(self, **params):
        cash_flows = params.get('cash_flows', [])  # List of cash flows
        discount_rate = float(params.get('discount_rate', 0.1))
        npv = sum([cf / ((1 + discount_rate) ** (i + 1)) for i, cf in enumerate(cash_flows)])
        return {"npv": round(npv, 2), "discount_rate": discount_rate * 100, "periods": len(cash_flows)}

class IRRCalculatorTool(BaseTool):
    async def execute(self, **params):
        return {"irr": "Mock: 15.5%", "note": "Real implementation needs numpy"}

class WorkingCapitalTool(BaseTool):
    async def execute(self, **params):
        current_assets = float(params.get('current_assets', 0))
        current_liabilities = float(params.get('current_liabilities', 0))
        wc = current_assets - current_liabilities
        return {"working_capital": wc, "current_ratio": round(current_assets / current_liabilities, 2) if current_liabilities > 0 else 0}

class InventoryTurnoverTool(BaseTool):
    async def execute(self, **params):
        cogs = float(params.get('cost_of_goods_sold', 0))
        avg_inventory = float(params.get('average_inventory', 0))
        turnover = cogs / avg_inventory if avg_inventory > 0 else 0
        return {"inventory_turnover": round(turnover, 2), "days_to_sell": round(365 / turnover, 1) if turnover > 0 else 0}

class DebtToEquityTool(BaseTool):
    async def execute(self, **params):
        debt = float(params.get('total_debt', 0))
        equity = float(params.get('total_equity', 0))
        ratio = debt / equity if equity > 0 else 0
        return {"debt_to_equity_ratio": round(ratio, 2), "total_debt": debt, "total_equity": equity}

class PriceToEarningsTool(BaseTool):
    async def execute(self, **params):
        stock_price = float(params.get('stock_price', 0))
        eps = float(params.get('earnings_per_share', 0))
        pe = stock_price / eps if eps > 0 else 0
        return {"pe_ratio": round(pe, 2), "stock_price": stock_price, "eps": eps}

class DividendYieldTool(BaseTool):
    async def execute(self, **params):
        annual_dividend = float(params.get('annual_dividend', 0))
        stock_price = float(params.get('stock_price', 0))
        yield_pct = (annual_dividend / stock_price * 100) if stock_price > 0 else 0
        return {"dividend_yield_percent": round(yield_pct, 2), "annual_dividend": annual_dividend}
