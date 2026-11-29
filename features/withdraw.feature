Feature: Cash withdrawal
  As an account holder
  I want to withdraw cash
  So that I can pay for things in cash

  Scenario: Successful withdrawal
    Given my account balance is 100 PLN
    When I withdraw 30 PLN
    Then my account balance should be 70 PLN