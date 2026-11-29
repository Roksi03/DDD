from behave import given , when , then
from account import Account

@given("my account balance is {balance:d} PLN")
def step_set_balance(context,balance):
   context.account = Account(balance)

@when("I withdraw {amount:d} PLN")
def step_withdraw(context,amount):
    context.account.withdraw(amount)

@then("my account balance should be {balance:d} PLN")
def step_check_balance(context,balance):
    assert context.account.balance == balance, f"Balance is {context.account.balance} PLN"
