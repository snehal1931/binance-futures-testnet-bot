import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from decimal import Decimal
from typing import Optional

from bot.config import Config
from bot.exceptions import ConfigError, ValidationError, BinanceAPIError, BinanceRequestError, TradingBotError
from bot.validators import validate_order_input
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.logging_config import setup_logging

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

def print_error(message: str):
    """Print an error message in a red panel."""
    console.print(Panel(message, title="Error", style="bold red"))

def print_success(message: str):
    """Print a success message in a green panel."""
    console.print(Panel(message, title="Success", style="bold green"))

def display_order_summary(symbol: str, side: str, order_type: str, quantity: Decimal, price: Optional[Decimal]):
    """Display the order details before sending."""
    table = Table(title="Order Request Summary", show_header=True, header_style="bold cyan")
    table.add_column("Field", style="dim", width=15)
    table.add_column("Value", style="bold")

    table.add_row("Symbol", symbol)
    table.add_row("Side", side)
    table.add_row("Type", order_type)
    table.add_row("Quantity", str(quantity))
    if order_type == "LIMIT":
        table.add_row("Price", str(price))
        table.add_row("Time In Force", "GTC")
    
    console.print(table)
    console.print("")

def display_order_response(response: dict):
    """Display the response from Binance in a formatted table."""
    table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")
    table.add_column("Field", style="dim", width=15)
    table.add_column("Value", style="bold")

    # Fields to extract and display
    fields = [
        "orderId", "symbol", "side", "type", "status", 
        "executedQty", "avgPrice", "price"
    ]
    
    for field in fields:
        if field in response:
            table.add_row(field, str(response[field]))

    console.print(table)
    console.print("")

@app.command()
def place_order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="Order side: BUY or SELL"),
    order_type: str = typer.Option(..., "--order-type", "-t", help="Order type: MARKET or LIMIT"),
    quantity: str = typer.Option(..., "--quantity", "-q", help="Order quantity"),
    price: Optional[str] = typer.Option(None, "--price", "-p", help="Order price (required for LIMIT orders)"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Validate and print order summary without executing"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose logging output to console")
):
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.
    """
    logger = setup_logging(verbose=verbose)
    
    try:
        # 1. Validate Config
        Config.validate()

        # 2. Validate Input
        v_symbol, v_side, v_type, v_qty, v_price = validate_order_input(symbol, side, order_type, quantity, price)
        
        # 3. Display Summary
        display_order_summary(v_symbol, v_side, v_type, v_qty, v_price)

        if dry_run:
            print_success("Dry run completed successfully. Inputs are valid.")
            return

        # 4. Initialize Client and Service
        console.print("[yellow]Sending request to Binance API...[/yellow]")
        client = BinanceFuturesClient(verbose=verbose)
        order_service = OrderService(client)

        # 5. Place Order
        response = order_service.place_order(v_symbol, v_side, v_type, v_qty, v_price)

        # 6. Display Response
        display_order_response(response)
        
        if response.get("status") == "NEW" or response.get("status") == "FILLED":
            print_success(f"Successfully placed {v_side} {v_type} order for {v_symbol}!")
        else:
            console.print(Panel(f"Order returned status: {response.get('status')}", title="Notice", style="bold yellow"))

    except ConfigError as e:
        logger.error(f"Configuration Error: {e}")
        print_error(f"Configuration Error:\n{e}")
    except ValidationError as e:
        logger.error(f"Validation Error: {e}")
        print_error(f"Validation Error:\n{e}")
    except BinanceAPIError as e:
        logger.error(f"Binance API Error (Code: {e.error_code}, Status: {e.status_code}): {e}")
        print_error(f"Binance API Error (Code: {e.error_code}):\n{e}")
    except BinanceRequestError as e:
        logger.error(f"Network/Request Error: {e}")
        print_error(f"Network/Request Error:\n{e}")
    except Exception as e:
        logger.exception(f"An unexpected error occurred: {e}")
        print_error(f"An unexpected error occurred:\n{e}")

if __name__ == "__main__":
    app()
