""" exception handling is useful to handle errors in the code"""

# 1 CUSTOM EXCEPTION
class InvalidPINError(Exception):
    """Raised when the entered PIN is incorrect"""
    pass


# 2 FUNCTION USING RAISE
def validate_pin(saved_pin, entered_pin):
    if entered_pin != saved_pin:
        raise InvalidPINError("Incorrect PIN entered")
    return "PIN verified"


# 3 FUNCTION USING TRY-EXCEPT
def withdraw_money(balance, amount, pin):
    try:
        
        validate_pin(1234, pin)

        
        if amount > balance:
            raise ValueError("Insufficient balance")

        
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        
        balance -= amount
        return f"Transaction successful. Remaining balance: {balance}"

    except InvalidPINError as e:
        return f"Security Error: {e}"

    except ValueError as e:
        return f"Transaction Error: {e}"

    except Exception as e:
        return f"Unexpected Error: {e}"

    finally:
        print("Session ended\n")



print(withdraw_money(5000, 1000, 1234))   
print(withdraw_money(5000, 7000, 1234))   
print(withdraw_money(5000, 1000, 1111))   
print(withdraw_money(5000, -500, 1234))  
