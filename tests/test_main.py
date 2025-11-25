import pytest
from unittest.mock import patch, call
from src.main import main

def test_cli_flow():
    """Test a full CLI flow: Insert coins, buy product, exit."""
    inputs = [
        "INSERT QUARTER",
        "INSERT QUARTER",
        "INSERT QUARTER",
        "INSERT QUARTER", # $1.00
        "SELECT COLA",
        "EXIT"
    ]
    
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        
        # Verify key outputs
        # Note: Exact calls might vary, so we check for presence of key strings in calls
        calls = [str(c) for c in mock_print.mock_calls]
        
        # Check initial state
        assert any("Display: INSERT COIN" in c for c in calls)
        
        # Check balance updates
        assert any("Display: $0.25" in c for c in calls)
        assert any("Display: $1.00" in c for c in calls)
        
        # Check dispensing
        assert any("Dispensed: COLA" in c for c in calls)
        assert any("Display: THANK YOU" in c for c in calls)
        
        # Check exit
        assert any("GOODBYE" in c for c in calls)

def test_cli_invalid_command():
    """Test invalid command handling."""
    inputs = [
        "INVALID",
        "EXIT"
    ]
    
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        
        calls = [str(c) for c in mock_print.mock_calls]
        assert any("INVALID COMMAND" in c for c in calls)

def test_cli_service_restock():
    """Test service restock command."""
    inputs = [
        "SERVICE RESTOCK COLA",
        "EXIT"
    ]
    
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        
        calls = [str(c) for c in mock_print.mock_calls]
        assert any("Display: RESTOCKED COLA" in c for c in calls)

def test_cli_invalid_inputs():
    """Test various invalid inputs to cover branches."""
    inputs = [
        "INSERT", # Missing arg
        "INSERT INVALID_COIN",
        "SELECT", # Missing arg
        "SELECT INVALID_PRODUCT",
        "SERVICE", # Missing arg
        "SERVICE INVALID_SUBCOMMAND",
        "SERVICE RESTOCK", # Missing arg
        "SERVICE RESTOCK INVALID_PRODUCT",
        "SERVICE PRICE", # Missing arg
        "SERVICE PRICE COLA", # Missing price
        "SERVICE PRICE COLA INVALID_PRICE",
        "SERVICE PRICE INVALID_PRODUCT 1.00",
        "RETURN", # Missing arg
        "RETURN INVALID",
        "EXIT"
    ]
    
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        
        calls = [str(c) for c in mock_print.mock_calls]
        # Just ensure it didn't crash and printed invalid messages
        assert calls.count("call('INVALID COMMAND')") >= 4 # Rough check
        assert any("INVALID COIN" in c for c in calls)
        assert any("INVALID PRODUCT" in c for c in calls)
        assert any("INVALID PRICE" in c for c in calls)

def test_cli_service_collect():
    """Test service collect command."""
    inputs = [
        "SERVICE COLLECT",
        "EXIT"
    ]
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        calls = [str(c) for c in mock_print.mock_calls]
        assert any("Display: COLLECTED $0.00" in c for c in calls)

def test_cli_service_price():
    """Test service price command."""
    inputs = [
        "SERVICE PRICE COLA 1.50",
        "EXIT"
    ]
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        calls = [str(c) for c in mock_print.mock_calls]
        assert any("Display: PRICE UPDATED: COLA $1.50" in c for c in calls)

def test_cli_return_coins():
    """Test return coins command."""
    inputs = [
        "INSERT QUARTER",
        "RETURN COINS",
        "EXIT"
    ]
    with patch('builtins.input', side_effect=inputs), patch('builtins.print') as mock_print:
        main()
        calls = [str(c) for c in mock_print.mock_calls]
        assert any("Returned: [<Coin.QUARTER: 0.25>]" in c for c in calls)

def test_cli_empty_input():
    """Test empty input handling."""
    inputs = [
        "",
        "   ",
        "EXIT"
    ]
    with patch('builtins.input', side_effect=inputs), patch('builtins.print'):
        main()
        # Should just loop and exit

